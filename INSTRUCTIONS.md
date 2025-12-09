# Subway Surfers No-Coin AI

This project trains an Artificial Intelligence to play **Subway Surfers** with the specific goal of **avoiding coins**.

## 1. Prerequisites

### Install Python
Ensure you have Python 3.8 - 3.10 installed (Stable Baselines3 works best with these versions).

### Install Dependencies
Open a terminal (Command Prompt) in this folder and run:
```bash
pip install -r requirements.txt
```

If you have an NVIDIA GPU, make sure you have installed CUDA so `torch` can use it.

## 2. Setup

The AI needs to know where the game is on your screen.

1. Open your web browser and go to your Subway Surfers game (e.g., on Poki or CrazyGames).
2. Run the setup tool:
   ```bash
   python setup_tool.py
   ```
3. Follow the on-screen prompts:
   - **Game Window**: Move mouse to Top-Left of the game view -> Press `1`. Move to Bottom-Right -> Press `2`.
   - **Coin Counter**: Draw a box specifically around the number of coins. The AI detects coin collection by watching this box change.
   - **Restart Button**: Hover over the "Play Again" button location and press `1`.

This creates a `config.json` file.

## 3. Train the AI

To start teaching the AI:

```bash
python train.py
```

- Switch to the game window immediately after running this command.
- The AI will start pressing keys randomly at first.
- **Goal**: It gets +1 point for every step it survives. It gets -100 points (penalty) if the Coin Counter changes (meaning it touched a coin).
- Training can take hours. Press `Ctrl+C` to stop and save the current progress.

## 4. Watch it Play

To see the trained model in action:

```bash
python play.py
```

## Tips for Best Results
- **Keep the window position fixed**: Do not move or resize the browser window after running `setup_tool.py`.
- **Coin Counter**: Make sure the box you draw around the coin counter *only* contains the numbers. If it includes flashing animations behind it, the AI might get confused.
