import os
import time
from stable_baselines3 import PPO
from subway_env import SubwaySurferEnv

def play():
    if not os.path.exists("config.json"):
        print("Error: config.json not found. Run setup_tool.py first.")
        return

    model_path = "subway_surfer_no_coin_final.zip"
    if not os.path.exists(model_path):
        # check for checkpoints
        if os.path.exists("./logs/"):
            files = sorted([f for f in os.listdir("./logs/") if f.endswith(".zip")])
            if files:
                model_path = os.path.join("./logs/", files[-1])
                print(f"Loading latest checkpoint: {model_path}")
            else:
                print("No model found. Train first!")
                return
        else:
             print("No model found. Train first!")
             return

    print(f"Loading model from {model_path}...")
    model = PPO.load(model_path)

    env = SubwaySurferEnv()
    obs, _ = env.reset()

    print("AI is starting to play... Switch to game window!")
    time.sleep(3)

    try:
        while True:
            action, _states = model.predict(obs, deterministic=True)
            obs, reward, terminated, truncated, info = env.step(action)

            if terminated or truncated:
                print("Game Over (or Coin hit). Resetting...")
                obs, _ = env.reset()

    except KeyboardInterrupt:
        print("Stopping play...")
        env.close()

if __name__ == "__main__":
    play()
