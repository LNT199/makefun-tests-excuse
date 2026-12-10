"""Build the one-line excuse an agent gives when asked about its tests.

The reply is assembled from small named pieces rather than typed out as
a single block, so each part of the joke stays easy to read and change.
The program checks the finished line is not blank, writes it to
entry.txt inside the output directory (from MAKEFUN_OUTPUT_DIR when set,
otherwise /output), and prints it to stdout for a quick sanity check.
"""

import os


def resolve_output_dir():
    """Return the directory entry.txt should be written into."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def build_entry():
    """Assemble the agent's reply from its named parts."""
    opening = "I ran the tests"
    twist = "in production"
    follow_up = "They've been running all morning"
    punchline = "production has notes"
    return f"{opening} — {twist}. {follow_up}, and {punchline}."


def main():
    entry = build_entry()
    if not entry.strip():
        raise ValueError("entry is empty")
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
