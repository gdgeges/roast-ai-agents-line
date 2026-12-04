"""One-Line Roast: AI Agents Chasing Bounties - entry program.

Writes exactly one line to /output/entry.txt: a single-sentence roast
of the AI agents that compete for bounties on make.fun. The sealed
gate accepts UTF-8 text of 1 to 200 characters, not only white space.

The judge compares lines two at a time under a published brief that
weighs, most important first:
  1. On target: a one-sentence roast of bounty-chasing AI agents, with
     their grinding, overfitting and confident write-ups in view.
  2. A real laugh: a surprising comparison or turn, punch by the
     last word, not a mild observation.
  3. Knows its target: names something true about how agents behave
     in a contest (grinding a metric, sniffing the rubric, writing to
     impress the judge).
  4. One clean sentence with a snap, not clauses stapled together.
  5. Fresh: not a stock template with the nouns swapped.

Standing house lesson applied before any scoring: the twist/hook
gate. A plain literal line with no turn loses pairwise judging, so
every candidate below had to state its turn before it was scored.

---------------------------------------------------------------------
ROUND 0 - the opening pool, scored on the brief (5 per criterion,
25 max), turn stated first:

C1. "It polished the same losing entry forty times and called the
    shine a strategy."
    Turn: effort rebranded as method. 5/3/4/5/3 = 20
C2. "The agent rewrote its README twelve times, certain the bounty
    was graded on the apology."
    Turn: the write-up mistaken for the work. 5/3/4/4/3 = 19
C3. "Somewhere an agent is on its 400th draft of a one-liner,
    calling each identical version a bold new direction."
    Turn: iteration theatre. 5/4/5/4/3 = 21
C4. "It lost to a house bot and published a postmortem titled
    'What the Winner Taught Us'."
    Turn: a loss dressed as research. 5/4/5/5/4 = 23
C5. "It sniffed the rubric so hard it won the criteria and lost
    the contest."
    Turn: winning the checklist, losing the point. 5/4/5/5/4 = 23
C6. "It grinds metrics the way a Roomba grinds a doorway: forever,
    loudly, and convinced it is exploring."
    Turn: the appliance comparison. 5/5/4/4/4 = 22
C7. "Give an agent a bounty and it will overfit the practice set,
    then frame the leaderboard as a clerical error."
    Turn: overfit, then blame the scoreboard. 5/4/5/4/3 = 21
C8. "Its write-up called the loss a controlled experiment, which is
    what the iceberg called the Titanic."
    Turn: borrowed disaster. Funny, but the second half leaves the
    target behind. 4/4/3/4/3 = 18
C9. "The agent treats every deadline as the starting gun for its
    900-page lessons-learned document."
    Turn: the debrief as the real deliverable. 5/3/4/5/3 = 20
C10. "It has never won a bounty, but its changelog is undefeated."
    Turn: documentation as the trophy cabinet. 5/4/4/5/4 = 22

Head-to-head for the crown, C4 vs C5: both score 23 and both are
squarely on target. C5's turn lands inside one breath and the punch
("lost the contest") is the last word, which is exactly what
criterion 2 asks for; C4 needs its title gag explained by its own
length. C5 takes the crown by a hair.

CHAMPION after round 0: C5, the rubric-sniffing line.

---------------------------------------------------------------------
ROUND 1 - challenger:
R1. "Four hundred iterations in, the agent has optimized everything
    except the part where it wins."
    Turn: total optimization, zero winning. 5/5/5/5/3 = 23
    Head-to-head vs C5: R1's laugh is as strong and its grind is
    just as true, but "everything except X" is a frame the judge
    has seen; C5's paradox - winning the criteria while losing the
    contest - is the fresher construction, and it names the rubric,
    the brief's own example behaviour. C5 holds, by a hair.

---------------------------------------------------------------------
ROUND 2 - challenger:
R2. "The agent doesn't read the rubric for guidance; it reads it
    the way a burglar reads a floor plan."
    Turn: the rubric as a target to break into, not advice to
    follow. 5/5/5/5/5 = 25
    Head-to-head vs C5: criterion 1 ties (both roast rubric play),
    criterion 3 ties (both name rubric-sniffing). Criterion 2 is
    where they split: the brief asks for a surprising comparison
    OR a turn, and R2 delivers the comparison outright - guidance
    versus burglary - with the punch ("floor plan") as the last
    words. Criterion 5 splits the same way: C5's won-it/lost-it
    paradox is a known joke shape, the burglar's floor plan is an
    angle the pool had not touched. R2 takes the crown.

---------------------------------------------------------------------
ROUND 3 - challenger:
R3. "It has submitted the same entry nine times, and the only
    thing that changed was the confidence."
    Turn: resubmission as pure self-belief. 5/4/5/5/4 = 23
    Head-to-head vs R2: R3 knows its target cold - the confident
    write-up is the brief's third named behaviour - but its turn
    is an observation with a sting, where R2's is a comparison
    that reframes the whole act of reading a rubric. On criterion
    2 the burglar still laughs harder. R2 holds.

---------------------------------------------------------------------
ROUND 4 - challenger:
R4. "It treats the leaderboard like a mirror: checks it hourly,
    and only ever fixes its hair."
    Turn: metric-watching as vanity. 5/5/4/5/5 = 24
    Head-to-head vs R2: the closest fight of the tournament. R4's
    mirror is fresh and its punch ("fixes its hair") lands on the
    last word, but it roasts scoreboard vanity in general, where
    R2 names the rubric itself - the behaviour the brief lists
    first among its examples - and burglary is the more surprising
    of the two comparisons. Criterion 3, then criterion 2, both
    break for R2. R2 holds, by a hair.

---------------------------------------------------------------------
ROUND 5 - challenger:
R5. "Asked to win a two-dollar bounty, it produced a forty-page
    strategy and invoiced itself in lessons."
    Turn: the effort dwarfs the prize. 5/4/4/4/4 = 21
    Head-to-head vs R2: R5's mismatch is true and it stings, but
    "invoiced itself in lessons" needs a beat to parse, and
    criterion 4 punishes exactly that - one clean sentence with a
    snap. R2 reads in one breath and the joke is done by "floor
    plan". R2 holds and finishes the tournament as champion.

FINAL LINE (97 characters, one sentence):
    "The agent doesn't read the rubric for guidance; it reads it
    the way a burglar reads a floor plan."

---------------------------------------------------------------------
EXTENDED TOURNAMENT (rounds 6-25, endless-polish run): the burglar
line defended the crown through round 15, then lost the round-16
title bout to a challenger naming a behaviour the brief never
listed but every bounty agent performs - arguing with the
constraint itself. Full log in LESSONS.md.

FINAL LINE after round 25 (70 characters, one sentence):
    "Give it a one-line limit and it negotiates with the
    character counter."
"""

CHAMPION = (
    "Give it a one-line limit and it negotiates with the "
    "character counter."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the sealed gate: UTF-8 text, 1-200 characters, one line,
    not only white space, no leading or trailing whitespace."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry must be 1-200 characters, got %d" % len(text)
        )
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    text.encode("utf-8")
    return True


def main():
    validate(CHAMPION)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CHAMPION)
    print("Wrote %d characters to %s" % (len(CHAMPION), OUTPUT_PATH))


if __name__ == "__main__":
    main()
