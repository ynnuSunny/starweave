# Starweave

Pilot a mint-winged shuttle through a field of drifting crystals. Build a constellation by flying through five gold stars. Each star becomes a point in your drawing, so your path determines the final shape.

## Play

Install uv and use a graphical desktop with Python 3.13 support. From the project directory run:

    uv run main.py

Turn with A and D. Fly forward with W or reverse with S. Hold Space to fire. The ship wraps across screen edges. Esc exits. Press R after a win or collision to play again.

Large crystals split into faster fragments. Only the smallest ones release light. Fire from a distance, wait for a clear path, then collect the gold star. A collision ends your run.

## Project

Built with Python and Pygame for the Boot.dev Asteroids course. The simulation runs at up to 60 FPS. The game records local diagnostic snapshots and collision events in ignored JSONL files. All graphics are drawn with Pygame primitives.
