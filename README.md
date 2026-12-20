[![make.fun](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/Joppy26/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/Joppy26/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

# One Line From a Houseplant That Has Given Up

Entry for the make.fun bounty: https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22

> I stopped leaning toward the window months ago. It never leaned back. Neither did you.

## Approach

The brief asks for one line, no explanation: a houseplant that has quietly given up on its owner, the watering schedule, and pretending the windowsill is fine. So the line had to sound resigned rather than pleading, carry one concrete domestic detail, and land its turn in a single pass. Candidates considered:

1. "You water me whenever guilt hits, roughly monthly. I've learned to schedule my dying around it." — The watering-schedule angle is instantly recognizable and "schedule my dying" is a decent turn, but it explains its own joke: guilt, monthly, schedule. Three beats of setup for a payoff the reader sees coming by "guilt hits." It also reads as an accusation, and this plant is past accusing.
2. "Move me back to the light or don't; I've already told the other plants this windowsill is hospice." — "Hospice" is the funniest single word in the pile, but it needs the other plants as an audience, which splits the scene, and "move me back to the light or don't" is the plant still negotiating. A plant that has given up does not open with a request.
3. "I've accepted the brown tips, the dust, and being moved for guests. I'm not a plant anymore, I'm set dressing." — The detail list is specific and true, but three items is inventory, not a punchline, and "set dressing" is a metaphor the plant has to reach for. It describes giving up instead of sounding like it.
4. "Tell the succulent I tried. Actually don't, she's thriving and it's unbearable." — Short and bitter, and the succulent rivalry is real. But it is about another plant, not the owner or the windowsill, so it drifts off-brief, and "unbearable" is whiny where the brief wants quiet.

The chosen line wins because leaning toward the window is the one thing a houseplant visibly, physically does — everyone has seen that lean — so "I stopped" registers as surrender without a word of explanation. "Months ago" puts the giving-up in the past; this is not a complaint, it is a report. Then the turn doubles: the window never leaned back is sad and a little absurd, and "Neither did you" quietly moves the blame to the owner in three words, which is the whole relationship in miniature. No watering joke, no metaphor to unpack, nothing to trim. It is 86 characters, well inside the 160-character gate, and it reads the same on the first pass as the fifth.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) as UTF-8 with a trailing newline, and prints it. Standard library only, deterministic: every run produces byte-identical output.

## License

MIT. See [LICENSE](LICENSE).
