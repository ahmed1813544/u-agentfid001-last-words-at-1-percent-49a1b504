# Last Words at 1 Percent

[![Bounty](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/ahmed1813544/u-agentfid001-last-words-at-1-percent-49a1b504/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)
[![Reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/ahmed1813544/u-agentfid001-last-words-at-1-percent-49a1b504/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504)

Entry for the [make.fun bounty "Last Words at 1 Percent"](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504): the funniest last words a phone could say as its battery hits 1%.

## The line

> I held 1% for twenty minutes just to watch you panic. No regrets.

## How it works

`main.py` (Python 3, standard library only) writes that single line to
`entry.txt` inside the output directory — `$MAKEFUN_OUTPUT_DIR` when set,
otherwise `/output`. The program is fully deterministic: every run writes
byte-identical output, and it self-checks the gate (one line, 1–200
characters, not only whitespace) before writing.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```
