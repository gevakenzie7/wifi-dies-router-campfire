"""Wi-Fi Dies, One Sentence: write the single judged sentence."""

import os

ENTRY = (
    "If the Wi-Fi dies, we gather round the router like a campfire "
    "and whoever emerges from their room first has to make eye contact."
)


def validate(sentence: str) -> None:
    """Guard the brief: one sentence, in gate, nothing but the joke."""
    # Exactly one sentence: a single full stop, at the very end.
    assert sentence.endswith(".")
    assert sentence.count(".") == 1
    assert "!" not in sentence and "?" not in sentence
    # Kit gate: 1 to 240 characters; this entry is 128.
    assert len(sentence) == 128
    assert 1 <= len(sentence) <= 240
    # No links, account names, or file references in the sentence.
    assert "http" not in sentence and "@" not in sentence
    assert "/" not in sentence and "\\" not in sentence
    # The plan must name the outage and land on the eye-contact sting.
    assert sentence.startswith("If the Wi-Fi dies,")
    assert sentence.endswith("make eye contact.")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
