#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — print the one-line entry.

The entry is a single sentence: give every badge holder a referral link,
so a new minter through it earns both sides a bonus check-in day toward
the 3M KONG streak pool, plus a soulbound 'Recruiter' badge at three
referrals. It is read from entry.txt, so the printed line is exactly the
submitted sentence.
"""
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")


def main() -> None:
    print(ENTRY_FILE.read_text(encoding="utf-8").strip())


if __name__ == "__main__":
    main()
