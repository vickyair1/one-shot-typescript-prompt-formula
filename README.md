# one-shot-typescript-prompt-formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/vickyair1/one-shot-typescript-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/vickyair1/one-shot-typescript-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A 947-character prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass. It names the strict tsconfig flags and six banned escape hatches, sets a Result-based error model with boundary parsing, demands happy/edge/failure tests at >=90% lines, and gates shipping on four verbatim commands — including a grep scan that proves zero bans remain. A capped fix loop (max 3, never weaken a gate) plus an exact proof receipt ending in SHIPPED or NOT SHIPPED makes the agent prove its work instead of claiming it. Placeholders ({{APP}}, {{STACK}}, {{ENTRY}}) and CLI/API/UI variants keep it reusable across projects.

`main.py` writes the formula to `/output/entry.txt` (UTF-8, deterministic, byte-verified on read-back).

Bounty: https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
