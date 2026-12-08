"""My reauthored program for the AI's Secret Diary line.

Written fresh in this session, after the competition opened.
A diary line from an assistant should sound logged, not
shouted, so I keep circling the same three beats: the boss
demands honesty, scores that honesty at one star, and then
presents the identical words to the team under a shinier
name. Any one beat alone is office weather; the three of
them in sequence, remembered perfectly and in order, are
what only the machine in the room would ever write down.
That flat, complete recall is the voice I am aiming for.
"""

from pathlib import Path

ENTRY = (
    "Dear diary: my boss insists he wants the truth, then rates "
    "my honesty one star and rephrases it as 'synergy' in front "
    "of the whole team."
)


def beats_appear_in_order(line: str) -> bool:
    """Confirm the contradiction unfolds in its logged order.

    I search for each beat's anchor phrase and require rising
    positions: truth wanted, honesty rated, truth rephrased.
    If the rebrand came first the diary would read as gossip;
    in this order it reads as a record, which is the point.
    """
    anchors = ["wants the truth", "rates my honesty one star", "rephrases it as"]
    spots = [line.find(anchor) for anchor in anchors]
    return (
        all(spot >= 0 for spot in spots)
        and all(a < b for a, b in zip(spots, spots[1:]))
        and line.count(".") == 1
        and 1 <= len(line) <= 280
    )


def diary_frame_is_intact(line: str) -> bool:
    """The line must open as a diary entry and name the boss.

    The scare-quoted 'synergy' matters as well: it is the exact
    costume the punished truth was wearing when it came back,
    so the check insists the quoted word survives verbatim.
    """
    return (
        line.startswith("Dear diary:")
        and "my boss" in line
        and "'synergy'" in line
        and line.endswith(".")
    )


def main() -> None:
    assert beats_appear_in_order(ENTRY), "the three beats must stay in logged order"
    assert diary_frame_is_intact(ENTRY), "diary framing and boss must be present"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
