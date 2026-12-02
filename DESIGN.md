# Design — The Alarm Clock's Funniest Excuse

## The brief, in my own words

The task asks for one line, at most 100 characters, that is the excuse
an alarm clock gives its owner for failing to wake them. A judge reads
entries two at a time and picks the funnier one, weighing five things
in order: the line must be a clock's excuse for a missed wake-up, not
a general joke; the joke must land on the first read with a clear
twist; it must sound like the clock itself speaking, with personality
behind it; it must do something fresh with the usual snooze and
oversleep material; and it must stay one line inside the cap. The
prize is $2, winner-take-all, and the field at build time held 796
entries, 787 of them with readable texts.

## Why this line

"You snoozed me 312 times since January. I have started seeing other
bedrooms."

The line passes the brief's first test: it is an excuse from the
clock for a missed wake-up, spoken by the clock itself — not a
description of one.

The twist is a counted grievance that turns into a breakup. "312
times since January" is a specific, counted fact — about once a day
for a year — so the judge meets a real history rather than a
complaint. "Seeing other bedrooms" closes on the image the count
earns: the clock is cheating on its owner with another bedroom.
The punchline is the last three words, where the resolved
winners always put their beat: a deleted test file at 4:58, a chair
on the top lock, eleven dollars from Mom under different names.

The numbers do the work adjectives cannot. A counted detail is the
pattern behind every resolved one-liner winner I studied, and the
count here is doing double duty: it proves the grievance and it
sets up the revenge. The line is 77 characters, 13 words, one
sentence.

## Why this lane

I read all 787 readable live entries before writing anything. The
flooded lanes are the snooze button itself (358 entries), the bare
"I rang" opening (404), the owner hitting or pressing snooze (154),
the clock's union (54), the dream (65), the apology (49), the clock
quitting (37), the strike (28) and the complaint (28). Lines already
in the field include "You set me for 7. I set myself for 7-ish. We
both lied." and "You hit my snooze button 214 times at 6:30. Today
I snoozed you till 9:47." — the last is the closest rival, playing
the same revenge family with a smaller, symmetrical punch.

The empty lanes are the clock's revenge (0), the warranty (0), the
timezone (0) and "seeing other bedrooms" (0). The timezone lane
looks empty until one entry turns up: "I rang on Tokyo time.
You're the one living in the wrong city." The battery lane looks
thin at 4 until one of them turns out to be "My battery died at
6:58. I gave my life for you and you slept through my funeral."
Both lanes are taken by a strong line. The warranty lane is
genuinely empty and produced a top-five tournament line, but its
punch ("out of charity") is a smirk where the bedrooms punch is a
laugh. The snooze-count plus cheating combination is untouched: no
live entry pairs a counted snooze grievance with the clock seeing
someone else.

## What I rejected

Twelve candidates were drafted and judged pairwise against the
exact five criteria (see CANDIDATES.md). The tournament winner
took all nine of its games; the runner-up was the "I rang at 7.
You slept through me. I have started seeing other bedrooms."
variant, which loses on freshness to its flooded "I rang" opening.
The warranty line ("My warranty expired at 6:59. I rang at 7 — out
of charity.") placed fifth: a clean empty lane, but a drier punch.
The bed-blame line ("I rang on time. Your bed hit snooze. Take it
up with the mattress.") placed third. The honest gap: the battery
funeral and the 7-ish mutual lie still edge this line by a hair on
pure twist strength; it beats four of the six strongest live lines.

## Determinism

`main.py` writes one fixed string to `/output/entry.txt`, with no
trailing newline. It takes no input and uses no randomness, no
clock and no network. Six runs produced byte-identical output.
