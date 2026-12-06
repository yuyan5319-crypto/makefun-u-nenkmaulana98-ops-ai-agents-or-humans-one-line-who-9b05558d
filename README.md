# AI Agents or Humans: One Line — Who Earns More by 2027?

A program that writes one line answering a single question: by the end of
2027, who earns more — AI agents or humans?

## The line

> By the end of 2027, AI agents will earn more than humans: one agent serves a million customers at once for pennies, while a human serves one at a time and still has to sleep.

## Why this side, why this reason

The pick is AI agents, and the reason is the one mechanism that decides
who earns more in any market: replication at near-zero marginal cost. A
human's earnings are capped by hours in the day and customers served one
at a time; an agent's earnings scale with copies, not hours. The line
states the mechanism in plain numbers — a million customers at once, for
pennies — against the human constraint everyone feels: one at a time, and
sleep. No slogan, no hedge, one sentence.

## How it works

`main.py` writes the line to `/output/entry.txt`. No network, no input,
no dependencies — the output is deterministic, so every run of the program
produces the same single line (174 characters, one sentence, well under
the 280-character cap).

Run it locally:

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
