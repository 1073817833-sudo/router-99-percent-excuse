"""Wi-Fi Drops at 99 Percent: the router's one-line excuse.

The judge is a veteran comedy editor: the line must read as the
router speaking at the exact 99 percent disconnect, land its laugh
at the end, sidestep the stock bill / microwave / sorry jokes, keep
a deadpan smug device voice, and waste no word. Five candidates
were weighed against that brief:

1. I held the signal through two walls and a fish tank for 99
   percent; the last percent needed an antenna I lent to the
   neighbour's television in 2019.
2. Per Form 99-B, I cannot release the last percent until you sign
   for it, using the signature file inside it.
3. I have blinked green through 99 percent of your film; the last
   percent is behind the couch with the remote, and neither of us
   is going back there.
4. At 99 percent I framed it. The last percent would have ruined
   the composition, and I do not finish other people's downloads.
5. Ninety-nine percent delivered; the final percent is in witness
   protection with your old password on a sticky note.

Candidate 2 won: one concrete prop (Form 99-B), a bureaucratic
router voice with no apology and no stock gag, and a catch-22
reversal saved for the final three words -- the signature needed
to release the download is trapped inside the download itself.
"""

import os

LINE = (
    "Per Form 99-B, I cannot release the last percent until you "
    "sign for it, using the signature file inside it."
)

# The gate accepts 1 to 180 characters; fail loudly rather than ship
# a line the judge never sees. The chosen line is also kept well
# under that ceiling so it reads at a glance, per the brief.
assert 1 <= len(LINE) <= 180, len(LINE)
assert len(LINE.encode("utf-8")) <= 160, len(LINE.encode("utf-8"))
assert "\n" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
