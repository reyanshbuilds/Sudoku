# Sudoku Game (Tkinter)

A desktop Sudoku game written in Python using Tkinter. Choose from three grid sizes, fill empty cells by clicking, check your answers, reveal the solution, or reset for a new puzzle.

> The supplied source file is named **`soduku.py`** (not `sudoku.py`). Commands below use the actual filename.

## Features

- **Three modes:** 4×4 (2×2 boxes), 9×9 (3×3 boxes), and 16×16 (4×4 boxes).
- **Randomized puzzles:** The program creates a valid completed grid pattern, shuffles its digit labels, and hides half the cells.
- **Click-to-enter:** Click an editable cell to cycle through available numbers and a blank entry.
- **Submit:** Compare the current board with the program's stored solution. Status displays **You Solved It!** or **Try Again**.
- **Auto Solve:** Fill every cell with the stored solution.
- **Reset:** Generate another puzzle in the current mode.
- **Mode slider:** Switch grid sizes without restarting the application.

## Requirements

- Python 3
- Tkinter (usually bundled with Python, but may need a separate OS package)
- A graphical desktop environment

The code also uses Python's built-in `random` module. **No third-party Python packages are required.**

## Run the Game

1. Save `soduku.py` in a folder on your computer.
2. Open a terminal in that folder.
3. Run:

   ```bash
   python soduku.py
   ```

   On systems where Python 3 is invoked as `python3`, use:

   ```bash
   python3 soduku.py
   ```

A Tkinter window opens with the Sudoku board and controls.

## How to Play

1. **Select a mode** using the slider at the top:
   - `0`: 4×4 Sudoku
   - `1`: 9×9 Sudoku
   - `2`: 16×16 Sudoku
2. **Fill blank cells** by clicking them repeatedly to cycle through numbers (and an empty option). Pre-filled clues are disabled.
3. Click **Submit** to check the board against the saved solution.
4. Click **Auto Solve** to reveal the solution, or **Reset** to start a new puzzle in the selected size.

### Sudoku Rules

Fill the board so that each row, each column, and each outlined subgrid contains every number from `1` through the grid size exactly once. For example, a 9×9 board uses numbers 1–9 in every row, column, and 3×3 box.

## Project Structure

```text
project-folder/
├── soduku.py
└── README_sudoku.md
```

All application logic is contained in `soduku.py`:

- `Setup`: Creates the grid, generates a completed pattern, shuffles digit labels, and hides cells.
- `Play`: Handles the mode slider, cell clicks, solution checking, auto-solve, and reset controls.
- `root.mainloop()`: Runs the Tkinter event loop.

## Implementation Notes and Limitations

- The window and canvas are fixed at **900×1100 pixels**, which may not fit smaller screens.
- The board is generated from a fixed valid pattern with randomized **digit substitutions**; it does not perform a full randomized puzzle generation process.
- Exactly half the cells (integer division) are hidden, regardless of mode.
- **Unique solutions are not checked.** A generated puzzle may allow more than one valid completion, but **Submit** accepts only the stored solution.
- The app does not draw prominent subgrid boundaries, so the smaller Sudoku boxes may be hard to distinguish visually.
- There is no timer, hint system, keyboard input, or difficulty selector in the supplied code.
- The initial slider is created with its default value, while the first board is initially constructed as 9×9. Moving the slider selects the corresponding mode.

## Possible Improvements

- Add visible borders around each subgrid.
- Generate puzzles with verified unique solutions and adjustable difficulty.
- Accept any valid Sudoku completion rather than only the stored solution.
- Add keyboard input, hints, undo, and a timer.
- Make the window responsive to different screen sizes.
- Set the slider's initial position to match the starting 9×9 board.

## License

No license was supplied with the source code. Add a `LICENSE` file if you plan to distribute the project under a specific license.
