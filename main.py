"""One line of advice for someone starting over.

Candidates considered, with honest critique:

1. "Put your toothbrush by the sink tonight; a place starts feeling
   yours when morning has somewhere to begin." (the V1 draft, run and
   checked at 106 characters) Concrete and doable tonight, but it
   quietly assumes the fresh start is a house move. A new job, a
   breakup, recovery, or a new city would not see themselves in it,
   and the second half drifts toward abstraction.

2. "Keep one familiar thing within reach and let the rest be new; you
   don't have to become a stranger to yourself too." (114 chars)
   The continuity insight is real and kind, but the action is vague
   ("keep a thing") and the closing clause explains rather than
   lands. It reads like a caption, not something you'd act on today.

3. "Find the nearest bench, bakery, and bus stop—ordinary places make
   a strange town yours faster than big plans." (109 chars) Specific
   and genuinely useful, but again relocation-only, and the warmth
   is low: it instructs without comforting anyone.

4. "Cook one meal you'd make for a friend, then sit down and eat it
   like you matter in this new life." (97 chars) Warm and actionable,
   but "like you matter" is therapy-speak, and it assumes a kitchen,
   ingredients, and an appetite on what may be the worst day.

Why V1 was revised: it only spoke to one kind of fresh start, and its
payoff was a mood rather than an insight. The moment every fresh
start shares is not unpacking — it is the first exhausted night when
you are sure you have made a terrible mistake. That is the moment
the final line speaks to.

Final line (100 characters): it names that exact doubt, gives three
things you can actually do today (eat, shower, sleep), and offers
permission instead of a lecture — the insight being that exhaustion
distorts judgment, so the verdict on the new life can wait for a
rested mind. The rhythm (long conditional, short triad, aphoristic
close) makes it tape-to-the-mirror memorable, and it avoids the worn
journey/chapter/silver-lining phrases and the flooded "start small"
angle entirely.
"""

import os

LINE = (
    "Before you decide starting over was a mistake, eat, shower, "
    "and sleep\u2014tired hearts make poor judges."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
