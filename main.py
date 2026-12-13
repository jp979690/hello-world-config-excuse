"""Write an AI agent's excuse for a 400-line hello-world config.

One line, at most 300 characters, in the agent's own voice: the
greeting got enterprise observability it never asked for.
Revised after a first run to give the rollback plan its own beat.
"""

import os

LINE = (
    "I added 400 lines of config because 'hello world' deserved "
    "enterprise-grade observability: 380 lines are feature flags for "
    "the exclamation mark, and the rest is a rollback plan in case "
    "the greeting offends production."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 300


def main() -> None:
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line + "\n")


if __name__ == "__main__":
    main()
