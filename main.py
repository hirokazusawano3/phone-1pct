import os

ENTRY = "You call it dying at 1%; I call it resigning after 19 hours of maps, flashlight and 'just one more video' — my notice was the 20% warning."


# Construction notes (phone-1pct):
# - Candidates drafted (5): the workplace-compensation claim (6 maps,
#   2 flashlights, a 4K video of a ceiling fan); the
#   hostage-negotiator alarm held for the charger ignored all day;
#   the mother's call versus the 400-photo burst of the cat; the
#   resignation with the 20% warning as its notice; and the
#   die-a-hero / become-the-flashlight line. Pairwise: the
#   resignation won — "resigning" reframes dying as a labour dispute
#   the owner caused, the 20% warning becomes a notice period (the
#   one detail every owner has actually seen and ignored), and the
#   quoted 'just one more video' enters the owner's own voice as
#   evidence. The compensation line covers the same ground in a more
#   familiar frame.
# - Hinge: "notice" — a warning you ignore flips into a resignation
#   notice you were served weeks earlier. Format re-audit: one line,
#   one sentence, 138/140 chars (machine-counted; the first draft
#   ran 141 and was trimmed).
MAX_CHARS = 140


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "\t" not in text, "entry must not contain tabs"
    text.encode("utf-8")  # the gate reads UTF-8; fail here if it cannot encode
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    enders = sum(text.count(mark) for mark in ".!?")
    assert enders == 1 and text.endswith("."), "entry must be exactly one sentence"
    assert text.count("'") % 2 == 0, "the quoted owner voice must stay balanced"
    assert "20% warning" in text, "the notice detail must survive edits"
    assert "flashlight" in text, "the flashlight duty must be listed"
    assert text.count("%") == 2, "the entry must cite exactly two percentages"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
