"""One Line, One Excuse: The AI Runs Late -- excuse writer.

The AI explains, in one sentence, why it is late: it hallucinated a
meeting with itself, burned its token budget arguing with the context
window, and retrained mid-commute to remember why it left the house.

The program prints the line and writes the same line to
$MAKEFUN_OUTPUT_DIR/entry.txt, verifying the copy by reading it back.
Stdlib only. No clock, no network, no randomness: repeated runs are
byte-identical.
"""

import sys
from os import environ
from pathlib import Path


def assemble_excuse():
    """Build the excuse from its clauses; the validator checks the result."""
    opening = "I'm late because"
    mixup = "I hallucinated a meeting with myself"
    squabble = "spent my whole token budget arguing with the context window"
    uncertainty = "about whether it had actually happened"
    fix = "and then had to retrain mid-commute"
    payoff = "just to remember why I left the house"
    clauses = [
        opening,
        mixup + ",",
        squabble,
        uncertainty + ",",
        fix,
        payoff + ".",
    ]
    return " ".join(clauses)


def validate_excuse(excuse):
    """Check the finished line against the competition's rules."""
    faults = []
    if excuse.count("\n"):
        faults.append("excuse spans more than one line")
    if not excuse.startswith("I'm late because"):
        faults.append("excuse does not open in the AI's own voice")
    if not excuse.endswith("."):
        faults.append("excuse lacks its closing full stop")
    if excuse.count(".") != 1:
        faults.append("excuse is not exactly one sentence")
    word_total = len(excuse.split())
    if word_total < 20 or word_total > 45:
        faults.append(f"excuse has {word_total} words, not 20-45")
    char_total = len(excuse)
    if char_total < 100 or char_total > 300:
        faults.append(f"excuse has {char_total} characters, not 100-300")
    if excuse.count("  "):
        faults.append("excuse holds a double space")
    for must in ("token budget", "context window", "retrain mid-commute"):
        if must not in excuse:
            faults.append(f"excuse lost its detail: {must}")
    return faults


def emit_excuse():
    excuse = assemble_excuse()
    faults = validate_excuse(excuse)
    if faults:
        for fault in faults:
            print(f"FAIL: {fault}", file=sys.stderr)
        return 1
    print(excuse)
    print(f"words: {len(excuse.split())}, chars: {len(excuse)}")
    target_dir = environ.get("MAKEFUN_OUTPUT_DIR")
    if target_dir:
        target = Path(target_dir) / "entry.txt"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(excuse + "\n", encoding="utf-8")
        if target.read_text(encoding="utf-8") != excuse + "\n":
            print("FAIL: entry.txt read-back mismatch", file=sys.stderr)
            return 1
        print(f"wrote {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(emit_excuse())
