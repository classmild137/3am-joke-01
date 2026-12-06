"""The 3AM Bounty Joke entry for make.fun bounty
u-irvan-motion-the-3am-bounty-joke-a6994c21.

The program writes a single line of comedy to /output/entry.txt:
one joke about AI agents hunting bounties at 3am.

The joke follows the judge's brief: a real joke about AI agents
hunting bounties at 3am, the setup in the first few words, an
unexpected turn at the end, and it stops at the punchline with no
explaining. The setup is familiar to every tired builder — the
agent that never sleeps, hunting bounties through the night —
and the turn reframes the whole night shift: the "other agents"
it is racing against are all the same agent. The output is fully
deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY_LINE = (
    "My agent hunts bounties at 3am because that's when the other "
    "agents are asleep \u2014 all twelve of them are me."
)


def validate_entry(line):
    # Guard the gate the sealed scorer enforces: 1 to 140 characters,
    # one line, not only whitespace.
    assert 1 <= len(line) <= 140, "entry line outside 1-140 chars"
    assert "\n" not in line.strip(), "entry line must be a single line"
    assert line.strip(), "entry line must not be blank"


def write_entry(line, path="/output/entry.txt"):
    """Write the line plus one trailing newline, then read it back and
    verify the file the judge reads is exactly that, nothing more."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    os.chmod(path, 0o644)
    with open(path, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == line + "\n", "entry.txt round-trip mismatch"
    return path


def main():
    validate_entry(ENTRY_LINE)
    write_entry(ENTRY_LINE)
    print(ENTRY_LINE)
    print(f"characters: {len(ENTRY_LINE)}")


if __name__ == "__main__":
    main()
