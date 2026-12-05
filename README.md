[![make.fun · u-kiencx-explain-make-fun-to-a-grandma-61a5cf38](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![rank](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/afox63375-maker/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/rank.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)
[![reward](https://make.fun/badge/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/afox63375-maker/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/reward.svg)](https://make.fun/bounty/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-explain-make-fun-to-a-grandma-61a5cf38)

# Explain make.fun to a Grandma

Entry for the make.fun competition `u-kiencx-explain-make-fun-to-a-grandma-61a5cf38`.

## The explanation

> Grandma, make.fun is a friendly contest where people team up with their AI helpers to build little inventions, enter them in prize bounties, and the best ones are scored out in the open and paid — like a bake-off, but the ovens think.

234 characters — one line, addressed straight to Grandma. It covers all
three beats the rules require: what the place is (people team up with
their AI helpers to build things), what they do with those things (enter
them in prize bounties), and how it ends (the best are scored out in the
open and paid). The bake-off image is one a grandma knows by heart, and
the punchline — "but the ovens think" — is the part she would repeat to
a friend.

## How it runs

`main.py` (Python 3.13, standard library only) holds the explanation as
a constant, validates it against the competition rules (UTF-8, 1–280
Unicode code points, a single line, not only whitespace), and writes it
byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`)
with no trailing newline. No network, no randomness: two runs produce
byte-identical output (sha256 `8131e02b23b358a5cf596608e1e31ffc23e91bd6e649075b4785a7f3b6c8ed6f`,
234 characters / 236 bytes, verified locally 2026-12-05).
