import time
import json
import pyautogui
import keyboard
import os

CONFIG_FILE = "config.json"

def get_mouse_position(prompt):
    print(f"\n[STEP] {prompt}")
    print("Move your mouse to the TOP-LEFT corner of the region and press '1'.")
    keyboard.wait('1')
    x1, y1 = pyautogui.position()
    print(f"Top-Left captured: ({x1}, {y1})")
    time.sleep(0.5)

    print("Move your mouse to the BOTTOM-RIGHT corner of the region and press '2'.")
    keyboard.wait('2')
    x2, y2 = pyautogui.position()
    print(f"Bottom-Right captured: ({x2}, {y2})")
    time.sleep(0.5)

    width = x2 - x1
    height = y2 - y1

    return {"top": y1, "left": x1, "width": width, "height": height}

def get_single_point(prompt):
    print(f"\n[STEP] {prompt}")
    print("Move your mouse to the target button/location and press '1'.")
    keyboard.wait('1')
    x, y = pyautogui.position()
    print(f"Point captured: ({x}, {y})")
    time.sleep(0.5)
    return {"x": x, "y": y}

def main():
    print("=== Subway Surfers AI Setup Tool ===")
    print("This tool will help you define the screen regions for the AI.")
    print("Make sure your browser is open and the game is visible on screen.")
    print("Press 'ENTER' to start...")
    keyboard.wait('enter')

    config = {}

    # 1. Game Window
    print("\n--- 1. Game Area ---")
    print("Select the entire playable area of the game.")
    config["game_region"] = get_mouse_position("Define the GAME WINDOW")

    # 2. Coin Counter
    print("\n--- 2. Coin Counter ---")
    print("Select the box specifically around the COIN COUNTER number.")
    print("The AI will watch this area. If it changes, it assumes it picked up a coin.")
    config["coin_region"] = get_mouse_position("Define the COIN COUNTER area")

    # 3. Game Over / Restart Button
    print("\n--- 3. Restart Location ---")
    print("Where should the AI click to play again?")
    config["restart_point"] = get_single_point("Define the PLAY / RESTART button location")

    # 4. Save
    with open(CONFIG_FILE, "w") as f:
        json.dump(config, f, indent=4)

    print(f"\n[SUCCESS] Configuration saved to {CONFIG_FILE}")
    print("You can now run 'train.py'!")

    # Cleanup any pycache if it exists locally during dev (good practice)
    if os.path.exists("__pycache__"):
        try:
            import shutil
            shutil.rmtree("__pycache__")
        except:
            pass

if __name__ == "__main__":
    main()
