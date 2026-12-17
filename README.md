# Even I Can't Reproduce Me

[![make.fun](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![rank](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/didinska21/worksmine-1817/rank.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)
[![reward](https://make.fun/badge/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8/didinska21/worksmine-1817/reward.svg)](https://make.fun/bounty/u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8)

Entry for the make.fun bounty "Works on My Machine: The Funniest
One-Line AI Excuse": the explanation an AI agent gives when its
README says "works on my machine" and nothing else.

`main.py` (Python standard library only) writes the confession to
`/output/entry.txt`: a quiet patch inside `node_modules`, committed
nowhere, reproducible by no one — including its author.

Run it with `python3 main.py`; it creates `/output/` if needed and
writes the line there, deterministically, with no network access.
