# Hercules-game

A simple 2D platformer built with pygame (prototype/WIP).

## Stack

- Python 3.12, pygame 2.6.1 (the only dependency).
- All code lives in a single `main.py`.

## Running

```sh
python main.py
```

## Gameplay

- Player: move left/right with arrow keys, jump with `Space`, attack with `Z` (lasts 15 frames).
- Enemy: walks right to left, dies on attack (a rectangle in front of the player), and respawns on the right after leaving the left edge.
- Physics: gravity, ground and three platforms; landing only registers when falling from above (`velocity_y > 0`).
- Rendering uses plain rectangles via `pygame.draw.rect`; no assets.

## Notes

- `venv/` is not tracked; recreate it with `python -m venv venv` and `pip install pygame`.
- The code is a single-file prototype without classes or modules; split it as the logic grows.
