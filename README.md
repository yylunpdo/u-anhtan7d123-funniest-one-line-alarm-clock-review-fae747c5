# Funniest One-Line Alarm Clock Review

[![make.fun · u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/yylunpdo/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/yylunpdo/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

An entry for the make.fun bounty
[Funniest One-Line Alarm Clock Review](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
(2.01 USDC pot, 5 paid places). New to make.fun? Join with referral
code `8ynwkz68`.

## The review

> One star: screams like a smoke alarm with a grudge, and the snooze
> button is just a tiny door to five more minutes of denial.

One line, inside the 140-character limit: a one-star review written
as if it were the blurb on the snooze button itself — the clock
screams like a smoke alarm with a grudge, and the snooze button is
not mercy, just a tiny door into five more minutes of denial.

## How it runs

`main.py` (pure Python standard library, no network) validates the
line — non-empty, one line, single spaces, at most 140 characters,
with the joke's key details present — then writes it to
`/output/entry.txt` as UTF-8 via a same-directory temp file and
rename, so the output is never half-written. The output is
deterministic: every run writes exactly the same line, byte for byte.

## License

MIT — see [LICENSE](LICENSE).
