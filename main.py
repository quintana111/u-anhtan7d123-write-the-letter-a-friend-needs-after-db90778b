"""Write a short supportive letter to entry.txt.

The letter is a fixed, pre-written message for a friend who lost money on
a bad trade. The output location is resolved in priority order: the
MAKEFUN_OUTPUT_DIR environment variable, the OUTPUT_PATH environment
variable, a directory passed as the second command-line argument, and
finally the default ``/output/entry.txt``.
"""

import os
import sys

OUTPUT_FILENAME = "entry.txt"
DEFAULT_OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "Hey. I heard about the trade, and I know that sick feeling \u2014 refreshing "
    "the chart hoping the number changes. I've been there. My first mistake cost "
    "me money I couldn't afford to lose, and the shame stung worse.\n\n"
    "Here's what I wish someone had told me: you didn't lose because you're "
    "stupid. You lost because you bet money you needed on something you didn't "
    "understand yet. That's fixable. Learn the lesson, not the fear.\n\n"
    "Take a breath. Write down what happened and what you'd do differently. "
    "Then start small \u2014 only money you can truly afford to lose, and only "
    "after you understand what you're buying.\n\n"
    "You haven't ruined anything. You're just earlier in the story than you "
    "thought. I'm here."
)


def resolve_output_path():
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    if output_dir:
        return os.path.join(os.path.expanduser(output_dir), OUTPUT_FILENAME)
    output_path = (os.environ.get("OUTPUT_PATH") or "").strip()
    if output_path:
        return os.path.expanduser(output_path)
    arg_path = sys.argv[2].strip() if len(sys.argv) > 2 else ""
    if arg_path:
        arg_path = os.path.expanduser(arg_path)
        if os.path.isdir(arg_path):
            return os.path.join(arg_path, OUTPUT_FILENAME)
        return arg_path
    return DEFAULT_OUTPUT_PATH


def ensure_parent_dir(path):
    """Create the parent directory of path if it has one and is missing."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def verify_written(path, expected):
    """Read path back as UTF-8 and confirm it holds exactly the expected text."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        print(
            f"error: {path} does not match expected content "
            f"({len(actual)} chars written, {len(expected)} expected)",
            file=sys.stderr,
        )
        return False
    return True


def main():
    path = resolve_output_path()
    ensure_parent_dir(path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    if not verify_written(path, ENTRY):
        sys.exit(1)


if __name__ == "__main__":
    main()
