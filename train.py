import os
from stable_baselines3 import PPO
from stable_baselines3.common.callbacks import CheckpointCallback
from subway_env import SubwaySurferEnv
import time

def train():
    print("Initializing Environment...")
    # Check if config exists
    if not os.path.exists("config.json"):
        print("Error: config.json not found. Please run 'python setup_tool.py' first.")
        return

    env = SubwaySurferEnv()

    # Create the agent
    # CnnPolicy is used because the observation is an image
    model = PPO("CnnPolicy", env, verbose=1, tensorboard_log="./ppo_subway_tensorboard/")

    # Save a checkpoint every 1000 steps
    checkpoint_callback = CheckpointCallback(save_freq=1000, save_path='./logs/',
                                             name_prefix='subway_model')

    print("Starting Training... (Press Ctrl+C to stop)")
    print("Switch to the game window IMMEDIATELY!")
    time.sleep(5) # Give user time to switch

    try:
        model.learn(total_timesteps=100000, callback=checkpoint_callback)
    except KeyboardInterrupt:
        print("Training interrupted. Saving model...")

    model.save("subway_surfer_no_coin_final")
    print("Model saved to 'subway_surfer_no_coin_final.zip'")
    env.close()

if __name__ == "__main__":
    train()
