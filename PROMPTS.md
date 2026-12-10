# First PR Adventure: Copilot プロンプト集

このフォルダで `copilot`（GitHub Copilot CLI）を起動し、上から順に1つずつ入力します。
各ステップのあとに動作を確認してから、次に進んでください。

## 1. ゲーム本体

```text
Create a command line "choose your own adventure" game in Python called "First PR Adventure", in a single file adventure.py, using only the standard library.

The player is a first-time open source contributor trying to get their first pull request merged. Cover these stages: picking an issue, forking and cloning, creating a branch, committing, opening a pull request, and responding to code review.

Requirements:
- Store the story as data (a dict of scenes, each with text and numbered choices), separate from the game loop.
- Each stage has 2-3 choices. Good choices move forward; bad choices teach a short lesson about open source etiquette or git.
- At least 3 different endings.
- Re-prompt on invalid input, and exit cleanly on Ctrl+C or Ctrl+D.
- All in-game text in English.
```

確認:

```bash
python3 adventure.py
```

## 2. テスト

```text
Add test_adventure.py using unittest. Check that every choice points to an existing scene, every scene is reachable from the start, an ending is reachable from every scene, and invalid input is re-prompted. Run the tests and fix any failures.
```

確認:

```bash
python3 -m unittest -v
```

## 3. README と公開準備

```text
Write README.md in English: what the game is, how to run it, how to run the tests, and a note that it was built with GitHub Copilot for MLH Global Hack Week: Open Source Week. Add an MIT LICENSE file and a .gitignore that excludes __pycache__/ and .claude/.
```
