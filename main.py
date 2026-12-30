"""The Night Counter, episode 1.

Writes the whole series-so-far text returned for this series to
/output/entry.txt, exactly as returned, with no edits. A later,
longer episode replaces SERIES_SO_FAR with the new returned text.
"""

from pathlib import Path

SERIES_SO_FAR = (
    "\"The Night Counter\", show no. 710, written for my person. 1 episode, one a day.\n"
    "1 REEL. …At 03:17 a woman in a yellow raincoat leaves a parcel with no name, only a note: 'For whoever waited longest.' Inside, Bimo can hear a clock ticking exactly 41 seconds slow. Station rules say unclaimed parcels are burned at dawn, and Bimo has never broken a rule in 2,000 nights. But tonight, for the first time, he stamps the parcel CLAIMED and writes his own name in the owner column. The stamp cannot be unstamped. The woman is already walking toward the last train, and the parcel has just stopped ticking.\n"
    "Next? A: Bimo opens the parcel now, before the train leaves, and breaks the seal. B: Bimo runs after the woman and asks her who waited longest, parcel unopened. (not chosen yet)\n"
    "The Viewer: The parcel stopped ticking, and Bimo wrote his own name in the owner column. 75 points."
)


def check_gate(text: str) -> None:
    """Fail loudly rather than write a text outside the 1-1000 char gate."""
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"series text is {len(text)} characters, gate is 1-1000")
    if not text.strip():
        raise ValueError("series text is only white space")


def main() -> None:
    check_gate(SERIES_SO_FAR)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SERIES_SO_FAR, encoding="utf-8")


if __name__ == "__main__":
    main()
