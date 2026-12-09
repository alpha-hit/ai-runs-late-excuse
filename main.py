"""One Line, One Excuse: The AI Runs Late -- one-line excuse writer.

Writes a single-sentence excuse, spoken by the AI itself, for why it is
late to $MAKEFUN_OUTPUT_DIR/entry.txt (and prints it). Stdlib only, no
clock, no network, no randomness: two runs produce byte-identical output.
"""

import os
import sys


def build_excuse():
    # The excuse, assembled from its parts so the checks below can
    # verify the finished line instead of trusting a literal.
    opener = "I'm late because"
    hallucination = "I hallucinated a meeting with myself"
    budget_argument = "spent my whole token budget arguing with the context window"
    doubt = "about whether it had actually happened"
    recovery = "and then had to retrain mid-commute"
    punch = "just to remember why I left the house"
    parts = [
        opener,
        hallucination + ",",
        budget_argument,
        doubt + ",",
        recovery,
        punch + ".",
    ]
    return " ".join(parts)


def check_excuse(line):
    """Verify the required properties from the finished line."""
    problems = []
    if "\n" in line:
        problems.append("line contains a newline")
    if not line.startswith("I'm late because"):
        problems.append("line does not open as the AI's own excuse")
    if not line.endswith("."):
        problems.append("line does not end with a period")
    sentences = [s for s in line.split(".") if s.strip()]
    if len(sentences) != 1:
        problems.append("line is not a single sentence")
    words = line.split()
    if not 20 <= len(words) <= 45:
        problems.append("word count %d outside 20-45" % len(words))
    if not 100 <= len(line) <= 300:
        problems.append("char count %d outside 100-300" % len(line))
    if "  " in line:
        problems.append("line contains a double space")
    for detail in ("token budget", "context window", "retrain mid-commute"):
        if detail not in line:
            problems.append("concrete detail missing: " + detail)
    return problems


def main():
    line = build_excuse()
    problems = check_excuse(line)
    if problems:
        for problem in problems:
            print("FAIL: " + problem, file=sys.stderr)
        return 1
    print(line)
    print("words: %d, chars: %d" % (len(line.split()), len(line)))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
        with open(path, "r", encoding="utf-8") as handle:
            written = handle.read()
        if written != line + "\n":
            print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
            return 1
        print("wrote " + path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
