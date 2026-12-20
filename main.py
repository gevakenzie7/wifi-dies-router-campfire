"""Wi-Fi Dies, One Sentence: write the single judged sentence."""

import os

ENTRY = (
    "If the Wi-Fi dies, we gather round the router like a campfire "
    "and whoever emerges from their room first has to make eye contact."
)


def main() -> None:
    # Exactly one sentence: a single full stop, at the very end.
    assert ENTRY.endswith(".")
    assert ENTRY.count(".") == 1
    assert "!" not in ENTRY and "?" not in ENTRY
    # Kit gate: 1 to 240 characters; this entry is 128.
    assert len(ENTRY) == 128
    assert 1 <= len(ENTRY) <= 240
    # No links, account names, or file references in the sentence.
    assert "http" not in ENTRY and "@" not in ENTRY and "/" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
