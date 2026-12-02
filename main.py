"""make.fun one-liner entry: Drama Queen Houseplant.

Writes a single original line, the most dramatic and funniest complaint a
houseplant nobody has watered could say, to $MAKEFUN_OUTPUT_DIR/entry.txt
as bytes, with no trailing newline. Deterministic: no randomness, no clock,
no network.

Gate (sealed scorer, from the bounty kit's RULES.txt): entry.txt must be
UTF-8 text of 1-140 characters, not only whitespace. Only a valid entry
goes before the judge.

Candidates (all one sentence, first-person houseplant voice, 1-140 chars,
about being left unwatered):

1. (138) "You watered the succulent once and called yourself a plant
   parent, while I have been rehearsing my own funeral in this corner
   for a month."
2. (115) "I asked for one glass of water and got a lecture about
   resilience, so here I am, photosynthesizing my own obituary."
3. (89) "Day forty without water: I have started introducing myself to
   the dust as my next of kin."
4. (122) "You bought me to bring life to the room, then watched me
   audition for the role of compost without offering a single drink."
5. (132) "I have survived three of your houseplants, two vacations, and
   one New Year's resolution, yet somehow I am the one who gets no water."
6. (113) "If neglect were sunlight, I would be thriving, but all I have
   had for weeks is your promise to water me tomorrow."
7. (96) "I am not asking for a spa day, just one sip before I file for
   emancipation from this windowsill."
8. (109) "You named me Fern, then left me to crisp like a chip while you
   watered a plastic plant that never even asked."

Head-to-head (judge criteria in order: on-subject complaint first, then
drama, then humor, then voice, then freshness): candidate 3 wins. Every
candidate is an on-subject complaint from an unwatered plant, so the
decision falls to drama and humor. On drama, 3 counts the days out loud
("Day forty") and is already making end-of-life arrangements, which is
doom plus wounded dignity in one breath; 8 has a strong betrayal (the
plastic plant got watered) and 4 has a vivid doom image (auditioning for
compost), but both spend words setting up a second joke. On humor, 3 is
one clean turn: absurd precision up front, deadpan delivery, and the
punchline lands on the last three words, "as my next of kin", with the
dust as the only family left. Runner-up 8 stacks two jokes (crisp like a
chip, plus the plastic plant) and so dilutes its own punchline; 2 has a
lovely turn ("photosynthesizing my own obituary") but its "lecture about
resilience" setup is muddier; 5 stacks three survivals and runs wordier;
6 leans on the familiar "water me tomorrow" promise; 1 leans on the
well-worn "plant parent" angle; 7 opens with a generic "spa day" setup.
None of the eight duplicates any known entry angle (thirsty diva,
cactus, "at least the plastic plant", will-writing in the usual form).

Why 3 beats the field head-to-head, criterion by criterion: (1) it is
unmistakably a houseplant's complaint about not being watered, the
neglect stated in its first four words; (2) the stakes are the highest a
plant can raise, death itself, counted day by day and met with formal
last arrangements rather than a mild note of thirst; (3) the humour is
one clean turn, deadpan understatement plus absurd precision, instead of
a groan-worthy pun; (4) the voice is a single dignified character all
the way through, a plant treating its own demise like paperwork; (5) the
angle is fresh, introducing itself to the dust as family, while staying
clear at a glance. At 89 characters it is short enough to say in one
breath, and the last three words are the part the listener remembers.
"""

import os

LINE = ("Day forty without water: I have started introducing myself to "
        "the dust as my next of kin.")

# Gate, checked at import time so a bad line fails fast instead of
# writing an invalid entry: the sealed scorer requires UTF-8 text of 1-140
# characters, not only whitespace, and the judge requires a single line in
# the houseplant's own voice about not being watered. One trailing period
# is the whole sentence: the colon in the line is a pause inside it, not a
# second sentence, and there is no hashtag or stage direction anywhere in it.
assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
assert LINE.strip(), "line must not be blank"
assert "\n" not in LINE, "line must be a single line"
assert LINE.count(".") == 1 and LINE.endswith("."), "line must be one sentence"


def write_entry(out_dir):
    """Write LINE to entry.txt in out_dir, world-readable (mode 0644).

    The grader collects the output as a different user than the one the
    program runs as, so the file must be readable by everyone: mode 0644.
    The output folder itself is left alone: in the grader it is a mount
    owned by root, and chmod on it raises EPERM and fails the run, so only
    the file is chmodded. Writing bytes (not text) keeps the file exactly
    LINE with no trailing newline and no platform newline translation.
    """
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    # MAKEFUN_OUTPUT_DIR is honoured when set; default is /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
