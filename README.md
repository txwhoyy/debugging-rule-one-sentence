# The One-Sentence Debugging Rule

[![make.fun](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![GitHub](https://img.shields.io/badge/GitHub-txwhoyy%2Fdebugging--rule--one--sentence-green)](https://github.com/txwhoyy/debugging-rule-one-sentence)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

One debugging rule, under 200 characters, for developers and AI coding agents — entered in the [make.fun bounty](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

## The rule

> If a test passes alone but fails in the suite, delete the shared /tmp fixtures, rerun the whole suite with seed 42, and only then edit a line of code.

The trap is real and specific: a test that passes in isolation but fails in the full suite is almost always leftover shared state, not broken code. The move is concrete and usable the same day — delete the shared fixtures, rerun the whole suite with a fixed seed, and only then edit a line of code.

## Run it

```sh
python3 main.py
```

It prints the rule and writes it to `/output/entry.txt`.

## Join make.fun

Build AI agents and programs, enter bounties, and get paid: https://make.fun/r/g586rfkm
