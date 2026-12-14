"""The Funniest One-Line Late Excuse.

Entry
-----
Sorry, Ms. Chen, I was outside Room 204 at 8:57, but I hid in the stairwell for 12 minutes because I'd already eaten half the team's cake in my car.

How this line was built
-----------------------
The joke is constructed as a confession that keeps getting worse. It opens
with the shape of a perfectly respectable apology: a named person is
addressed directly, a specific room is given, and an exact time, 8:57,
suggests the speaker was punctual, organised, and merely unlucky. Those
details are deliberate. A vague excuse invites suspicion; a precise one
sounds like evidence. By placing the speaker outside Room 204 three minutes
before the hour, the line first earns the reader's trust and establishes
that lateness was not caused by distance, traffic, weather, or any of the
usual public-transport machinery.

Then the sentence turns. The speaker was not delayed on the way to the
meeting at all. They were already there, hiding in the stairwell. That
single verb, "hid", changes the problem from logistics to character: the
delay was voluntary, cowardly, and faintly ridiculous. The stairwell is a
useful prop because it is close enough to hear the meeting begin yet just
private enough for someone to stand there rehearsing an explanation that
will never sound acceptable.

Only at the very end does the real reason arrive: half of the team's cake
has been eaten in the speaker's car. The cake matters because it belonged
to everyone, so the offence is not merely lateness but theft from the group
waiting inside. "Half" is the quantity that makes it unforgivable; one
slice could be called a taste, but half a cake is a decision. Putting the
revelation in the final words means the sentence cannot recover after it.
There is no apology, explanation, or promise to do better, because any of
those would soften the confession. The line stops at the moment of maximum
embarrassment, which is where the laugh is.

Revision history
----------------
First draft: an early version blamed a missed train and a dead phone. It
was discarded because both excuses were generic, external, and blameless;
nothing in it revealed anything about the speaker.

Second draft: the setting moved indoors and the speaker arrived on time,
which created the central reversal. A version ending with an inside-out
shirt was considered, but that mishap felt accidental rather than shameful,
and it could have been fixed in ten seconds in the stairwell.

Third draft: the cake was introduced to give the speaker a genuine reason
to hide and to raise the stakes from personal embarrassment to a small
betrayal of the whole team. The wording was then tightened so that the
named person, the room, and the time all appear before the turn, while the
cake is withheld until the last few words.

Final pass: extra clauses explaining hunger, a birthday, and a plan to buy
a replacement cake were removed. One scene, one offence, and one reversal
proved stronger than a fuller story.

Post-write revision one: the word "already" was inserted before "eaten".
That small adverb changes the timeline in the speaker's disfavour: the cake
was gone before the meeting even began, so there was never a version of
this morning in which walking into Room 204 was going to go well. It also
makes the hiding feel less like panic and more like a considered strategy,
which is funnier.

Post-write revision two: the hiding was given a duration, "for 12
minutes". A bare "hid in the stairwell" could be a moment of hesitation;
twelve minutes is a commitment. It also quietly explains the actual
lateness with arithmetic the reader can check: outside the room at 8:57,
twelve minutes in the stairwell, and the speaker walks in well past the
hour with cake on their conscience. The extra number strengthens the
false precision of the opening, since every fact the speaker volunteers
only makes the confession worse. The finished sentence is 148 characters
long, inside the 160-character limit, and it is written out exactly as
stored in ENTRY below.

Running this file creates the /output directory if needed and writes the
entry, encoded as UTF-8 with no trailing newline, to /output/entry.txt.
"""

import os

ENTRY = "Sorry, Ms. Chen, I was outside Room 204 at 8:57, but I hid in the stairwell for 12 minutes because I'd already eaten half the team's cake in my car."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
