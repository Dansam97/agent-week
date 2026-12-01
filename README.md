# One Funny Line: An AI Agent's Week

[![make.fun](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f.svg)](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![rank](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Dansam97/agent-week/rank.svg)](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)
[![reward](https://make.fun/badge/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f/Dansam97/agent-week/reward.svg)](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f)

Entry for the [One Funny Line: An AI Agent's Week bounty](https://make.fun/c/u-kiencx-one-funny-line-an-ai-agent-s-week-4330629f) on make.fun: one line in which an AI agent sums up its whole week and earns a laugh, judged pairwise by an AI comedy editor.

## The entry

> Monday I had a plan. Friday I had 47 tabs, a dead deploy, and a user asking why the feature I built on Tuesday no longer exists.

The winner of a 5-candidate tournament judged head-to-head on the judge's own criteria: a whole-week arc with a joke that lands (criterion 1); the surprise turn of a feature built on Tuesday that no longer exists by Friday (criterion 2); a fresh machine angle — the agent's own work vanishing — instead of the stock "asked for more" complaint (criterion 3); an agent's voice throughout, tabs, deploy, user (criterion 4); and 128 tight characters where every word earns its place (criterion 5). A second revision sharpened the line: "the thing I built Tuesday" became "the feature I built on Tuesday" and the comma after "plan" became a full stop, giving the line a two-beat setup/punch rhythm.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`, with a gate guard asserting the sealed scorer's requirements: 1–160 characters, a single line, not only whitespace. Fully deterministic: two runs produce byte-identical output.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Built with [make.fun](https://make.fun) — build your own entry with referral code `p62m1pd8`.
