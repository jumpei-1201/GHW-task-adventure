"""A small choose-your-own-adventure game about making a first pull request."""

SCENES = {
    "issue": {
        "text": (
            "First PR Adventure\n\n"
            "You are ready to contribute to an open-source project. "
            "First, choose an issue."
        ),
        "choices": [
            ("Start changing a random part of the project without checking.", "issue_lesson"),
            ("Pick a clearly labeled beginner issue and read its discussion.", "fork"),
            ("Ask the maintainers if a small, well-scoped issue is available.", "fork"),
        ],
    },
    "issue_lesson": {
        "text": (
            "A little context goes a long way. Check existing issues and project "
            "guidelines before starting work, so you do not duplicate effort."
        ),
        "choices": [
            ("End the adventure for now.", "stalled"),
            ("Choose an issue and check that nobody is already working on it.", "fork"),
        ],
    },
    "fork": {
        "text": (
            "You have found a suitable issue. Now you need your own copy of the "
            "project to work on."
        ),
        "choices": [
            ("Clone the original repository and plan to push directly to it.", "fork_lesson"),
            ("Fork the repository, then clone your fork to your computer.", "branch"),
        ],
    },
    "fork_lesson": {
        "text": (
            "Contributors usually cannot push to the upstream repository. Fork it, "
            "then clone your fork so your changes stay in your own workspace."
        ),
        "choices": [
            ("End the adventure for now.", "stalled"),
            ("Fork the project and clone your fork.", "branch"),
        ],
    },
    "branch": {
        "text": "Your fork is ready. How will you start making the change?",
        "choices": [
            ("Make the changes directly on your main branch.", "branch_lesson"),
            ("Create a descriptive branch for this issue.", "commit"),
        ],
    },
    "branch_lesson": {
        "text": (
            "A separate branch keeps your work focused and makes it easier to "
            "update your fork from upstream."
        ),
        "choices": [
            ("End the adventure for now.", "stalled"),
            ("Create a new branch for the issue.", "commit"),
        ],
    },
    "commit": {
        "text": "The change is ready. How will you save it in git?",
        "choices": [
            ("Commit every changed file without checking what is included.", "commit_lesson"),
            ("Use a vague message like 'stuff'.", "commit_lesson"),
            ("Review the diff, then make a focused commit with a clear message.", "pull_request"),
        ],
    },
    "commit_lesson": {
        "text": (
            "Review your diff before committing. Small, focused commits with "
            "descriptive messages help maintainers understand your work."
        ),
        "choices": [
            ("End the adventure for now.", "stalled"),
            ("Check the diff and create a clear, focused commit.", "pull_request"),
        ],
    },
    "pull_request": {
        "text": "Your commit is pushed to your fork. It is time to open a pull request.",
        "choices": [
            ("Open a PR with no description and ask for an immediate merge.", "pr_lesson"),
            ("Describe the change, link the issue, and explain how you tested it.", "review"),
        ],
    },
    "pr_lesson": {
        "text": (
            "A useful PR description gives reviewers context: what changed, why, "
            "and how you tested it. Link the related issue when possible."
        ),
        "choices": [
            ("End the adventure for now.", "stalled"),
            ("Update the PR with a clear description and testing notes.", "review"),
        ],
    },
    "review": {
        "text": (
            "A maintainer reviews your PR and requests a small change. "
            "How do you respond?"
        ),
        "choices": [
            ("Take the feedback personally and close the PR.", "closed"),
            ("Discuss the suggestion respectfully and explain your reasoning.", "discussion"),
            ("Thank them, ask questions if needed, make the update, and push it.", "merged"),
        ],
    },
    "discussion": {
        "text": (
            "A respectful discussion helps you and the maintainer find the right "
            "solution, even when you see things differently."
        ),
        "choices": [
            ("End the adventure for now.", "stalled"),
            ("Agree on an approach, update the PR, and respond constructively.", "merged"),
        ],
    },
    "merged": {
        "text": (
            "Your changes are approved and merged! You made your first open-source "
            "contribution. Congratulations!"
        ),
        "choices": [],
    },
    "closed": {
        "text": (
            "The PR is closed, but every contribution is a learning experience. "
            "Next time, treat review feedback as a chance to collaborate."
        ),
        "choices": [],
    },
    "stalled": {
        "text": (
            "Your adventure pauses here. You can return to the project when you "
            "are ready to continue."
        ),
        "choices": [],
    },
}


def play():
    """Run the game until an ending or an end-of-input signal."""
    scene_name = "issue"

    try:
        while True:
            scene = SCENES[scene_name]
            print(f"\n{scene['text']}")
            choices = scene["choices"]
            if not choices:
                return

            for number, (choice_text, _) in enumerate(choices, start=1):
                print(f"{number}. {choice_text}")

            while True:
                answer = input("Choose an option: ").strip()
                if answer.isdecimal() and 1 <= int(answer) <= len(choices):
                    scene_name = choices[int(answer) - 1][1]
                    break
                print(f"Please enter a number from 1 to {len(choices)}.")
    except (EOFError, KeyboardInterrupt):
        print("\nThanks for playing First PR Adventure. Goodbye!")


if __name__ == "__main__":
    play()
