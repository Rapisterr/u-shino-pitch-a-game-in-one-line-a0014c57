"""Pitch a Game in One Line — entry for make.fun bounty
u-shino-pitch-a-game-in-one-line-a0014c57.

Prints one game pitch in a single line and nothing else.
The grader captures this program's standard output as the entry text.
The line is at most 140 characters, names the game, shows its hook
in one concrete moment of play, and makes the reader want to play.
"""

PITCH = (
    'RUMOR RUN \u2014 You are the rumor: jump from baker to guard, '
    'twisting "stolen bread" into "stolen crown" before it reaches '
    "the queen."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
assert 1 <= len(PITCH) <= 140, f"pitch is {len(PITCH)} chars, over the 140 cap"

print(PITCH)
