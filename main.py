"""Explain Your Job to Grandma in One Line (make.fun).

Candidates drafted across modern jobs and dueled pairwise against the
judge criteria (clear job, laugh on one read, kitchen-table image,
originality, <=25 words, no jargon):

1. Cloud engineer: keep other people's photos in an invisible warehouse,
   called at 3 a.m. when the roof leaks.
   - vivid, but the job itself stays fuzzy behind the metaphor.
2. Data analyst: read a million grocery receipts to tell the shop why
   nobody buys the big soup cans on Tuesdays.
   - clear and relatable, but the laugh is gentle, not out loud.
3. Social-media manager: companies pay me to post photos of their
   sandwiches and beg strangers to call them delicious.
   - funny and clear; "beg strangers" is a strong beat.
4. Programmer: write instructions for a computer, then spend all day
   apologising to it for one missing comma.
   - clear, but the missing-punctuation joke is worn out (criterion 4).
5. Cybersecurity analyst: night watchman for a bank with no building,
   chasing burglars who sneak in through the telephone wires.
   - very grandma, but she may picture an actual guard, not the job.
6. AI trainer: teach a very clever robot to answer politely, mostly by
   telling it "no, not like that" ten thousand times.
   - fresh and relatable, though the job title never quite lands.
7. Project manager: paid to ask grown adults every morning what they
   did yesterday, what they will do today, and why it is late.
   - job named up front, plain words, and the daily interrogation is
     something every grandma recognises from her own table.

Duel: 7 beats 3 and 6 on the first differing criterion -- the laugh
lands on one read and the job is unmistakable; 5 is more poetic but
less clear, 2 clearer but less funny, 1 and 4 lose on clarity/freshness.
"""

import os

# Revision pass: v1 listed all three stand-up questions, which read like
# a report and left Grandma as a mere greeting. Dropping "every morning"
# and "what they'll do today" keeps the two funniest questions, and the
# freed words buy the real punchline -- Grandma already does this job at
# Sunday dinner for free. She is now inside the joke, the kitchen-table
# image criterion 3 asks for, and the line tightens from 24 to 21 words.
LINE = (
    "Grandma, I'm a project manager: I ask grown adults what they did "
    "yesterday and why it's late—your Sunday-dinner job, except paid."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert len(LINE.split()) <= 25
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        path = os.path.join("/output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
