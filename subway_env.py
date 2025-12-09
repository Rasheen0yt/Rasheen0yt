import gymnasium as gym
from gymnasium import spaces
import numpy as np
import cv2
import mss
import pyautogui
import time
import json
import os

# Define actions
# 0: Do nothing (optional, but usually better to always move in endless runners or just keep straight)
# But for Subway Surfers: Left, Right, Up, Down.
# Let's use: 0: No Op, 1: Left, 2: Right, 3: Up, 4: Down
class SubwaySurferEnv(gym.Env):
    def __init__(self, config_file="config.json"):
        super(SubwaySurferEnv, self).__init__()

        # Load config
        if not os.path.exists(config_file):
            raise FileNotFoundError(f"Config file '{config_file}' not found. Run setup_tool.py first!")

        with open(config_file, "r") as f:
            self.config = json.load(f)

        self.game_region = self.config["game_region"]
        self.coin_region = self.config["coin_region"]
        self.restart_point = self.config["restart_point"]

        # Screen capture setup
        self.sct = mss.mss()

        # Action space: 0: No-op, 1: Left, 2: Right, 3: Up, 4: Down
        self.action_space = spaces.Discrete(5)

        # Observation space: Grayscale image of the game (resized to 84x84 for efficiency)
        self.observation_space = spaces.Box(low=0, high=255, shape=(84, 84, 1), dtype=np.uint8)

        self.prev_coin_img = None
        self.last_action_time = 0
        self.steps_survived = 0

        # Game Over Detection
        self.consecutive_static_frames = 0
        self.last_obs = None

    def _get_observation(self):
        # Capture the game region
        sct_img = self.sct.grab(self.game_region)
        img = np.array(sct_img)

        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)

        # Resize to 84x84
        resized = cv2.resize(gray, (84, 84))

        # Add channel dimension (84, 84, 1)
        obs = np.expand_dims(resized, axis=-1)
        return obs

    def _check_coin_collection(self):
        # Capture coin region
        sct_img = self.sct.grab(self.coin_region)
        img = np.array(sct_img)
        gray = cv2.cvtColor(img, cv2.COLOR_BGRA2GRAY)

        current_coin_img = gray

        collected = False
        if self.prev_coin_img is not None:
            # simple absolute difference
            score = np.sum(cv2.absdiff(self.prev_coin_img, current_coin_img))
            # Threshold needs tuning, but if score > small number, pixels changed -> number changed -> coin collected
            if score > 500: # Arbitrary threshold, adjustable
                collected = True

        self.prev_coin_img = current_coin_img
        return collected

    def _check_game_over(self, current_obs):
        # Heuristic: If the screen hasn't changed significantly for X frames,
        # it means we are on the "Game Over" screen or "Paused".

        if self.last_obs is None:
            self.last_obs = current_obs
            return False

        # Calculate difference between current frame and last frame
        diff = np.sum(cv2.absdiff(current_obs, self.last_obs))

        # Update last obs
        self.last_obs = current_obs

        # If difference is very small (screen is static)
        if diff < 1000: # Threshold for "static screen"
            self.consecutive_static_frames += 1
        else:
            self.consecutive_static_frames = 0

        # If static for ~1 second (assuming 10 FPS roughly), then Game Over
        if self.consecutive_static_frames > 15:
            return True

        return False

    def step(self, action):
        # Execute Action
        if action == 1: pyautogui.press('left')
        elif action == 2: pyautogui.press('right')
        elif action == 3: pyautogui.press('up')
        elif action == 4: pyautogui.press('down')
        # 0 is no-op

        # Wait a tiny bit for frame update
        time.sleep(0.1)

        obs = self._get_observation()

        reward = 1.0 # Survival reward
        terminated = False
        truncated = False
        info = {}

        # Check Coins
        if self._check_coin_collection():
            reward = -100.0 # Huge penalty for touching a coin
            # Terminate episode if coin collected (Goal: Avoid EVERY coin)
            terminated = True
            print("Coin collected! Penalty applied.")

        # Check Game Over (Death)
        if self._check_game_over(obs):
            reward = -10.0 # Penalty for dying
            terminated = True
            print("Game Over detected (Screen Static).")

        self.steps_survived += 1

        return obs, reward, terminated, truncated, info

    def reset(self, seed=None, options=None):
        super().reset(seed=seed)

        print("Resetting game...")
        # Click restart
        x = self.restart_point["x"]
        y = self.restart_point["y"]

        # Click multiple times to ensure we get past menus
        pyautogui.click(x, y)
        time.sleep(0.5)
        pyautogui.click(x, y)
        time.sleep(1.0) # Wait for animation

        self.steps_survived = 0
        self.prev_coin_img = None
        self.consecutive_static_frames = 0
        self.last_obs = None

        # Initialize coin image baseline
        self._check_coin_collection()

        return self._get_observation(), {}

    def close(self):
        self.sct.close()
