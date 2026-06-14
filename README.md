# PyTorch Game of Life

A GPU-accelerated implementation of Conway's Game of Life using PyTorch for vectorized neighbor counting via convolution, with a PySide6 graphical interface.


## Features

You can interactively modify:

- **Simulation frequency**: Control the speed of generation updates
- **Grid size**: Resize the grid dimensions dynamically
- **Paint by mouse**: Click or drag to toggle cells between alive and dead states

## Modify the UI

1. Open the Qt Designer tool:
  ```bash
   pyside6-designer
  ```
2. Load and edit the UI file:
  - Open: `src/pytorch_game_of_life/gui/ui/main_window.ui`
  - Make visual changes with drag-and-drop
  - Save your modifications
3. Regenerate the Python code:
  ```bash
   pyside6-uic src/pytorch_game_of_life/gui/ui/main_window.ui \
     -o src/pytorch_game_of_life/gui/ui/main_window.py
  ```

## Run the Application

Start the simulation from the project root directory:

```bash
python -m pytorch_game_of_life
```

## Features Overview

**Backend:** PyTorch with GPU-accelerated convolution for fast cellular automaton computation.

**GUI:** PySide6 interface with simulation controls, grid configuration, and visualization options.

**Planned Features:** Pattern library, Custom colors, and more.


## Revision History

- **1.1.0**: Added drag and drop of known patterns
- **1.0.0**: Added MVVM GUI architecture with interactive controls
- **0.1.0**: Initial version with PyTorch ruleset implementation
