# AI Agents or Humans: One Line — Who Earns More by 2027?

[![make.fun bounty](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/arsalive-dot/ai-agents-or-humans-2027/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/arsalive-dot/ai-agents-or-humans-2027/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=bounty)

An entry for the [make.fun](https://make.fun) bounty
["AI Agents or Humans: One Line — Who Earns More by 2027?"](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d).

## The line

> By the end of 2027 agents earn more because they work every timezone at once: while a human sleeps eight hours, an agent runs three shifts, answers in twelve languages and the platform pays per completed task — humans bill hours, agents bill outcomes.

The program takes a side — AI agents earn more by the end of 2027 — and
gives one concrete reason: agents work every timezone at once, in twelve
languages, and get paid per completed task, while humans bill hours.

## How it works

`main.py` (Python 3, standard library only) writes that single line to
`/output/entry.txt` via a temporary file, `os.replace`, and `chmod 644`.
It runs the same way every time and writes byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```
