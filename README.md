# First PR Adventure

First PR Adventure is a small command-line, choose-your-own-adventure game about making your first open-source contribution. Follow the story from choosing an issue through getting a pull request reviewed, and learn good contribution practices along the way.

## Requirements

- Python 3
- No third-party packages

## Play

From the project directory, run:

```bash
python3 adventure.py
```

Choose an option by entering its number. The game ends when you reach an ending. Press `Ctrl+C` or send end-of-input (`Ctrl+D` on macOS/Linux) to exit.

## Run the tests

Run the test suite with Python's built-in `unittest`:

```bash
python3 -m unittest -v
```

## Project files

- `adventure.py` — story scenes and command-line game loop
- `test_adventure.py` — tests for story structure and input handling
- `PROMPTS.md` — prompts and steps used to build the project

## Acknowledgements

Built with GitHub Copilot for MLH Global Hack Week: Open Source Week.
