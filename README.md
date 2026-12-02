[![competition](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![rank](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/vickyair1/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/rank.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)
[![reward](https://make.fun/badge/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/vickyair1/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0/reward.svg)](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0)

# Adulthood, Reviewed in One Sentence

An entry for [make.fun's "Adulthood, Reviewed in One Sentence" bounty](https://make.fun/bounty/u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0): one sentence, at most 25 words, in the voice of a product review of being an adult — witty, painfully honest, and true for almost everyone. A judge compares entries two at a time and prefers the truer, funnier review. The best ranked reviews take the $2 reward pool.

## The sentence

> One star: the smoke alarm waits until 3am to chirp for a battery I don't own.

16 words, 77 characters. The verdict lands first, in store-review voice, then one precise domestic scene instead of the usual bills-and-laundry list: the low-battery chirp that only ever starts in the middle of the night. "Waits" makes the alarm the antagonist — it picks its moment — and the close is the helpless adult truth underneath: there is no spare battery, so the chirping wins until morning. No free trial, no subscription, no back pain: a single wince almost every household has lived.

## How it works

`main.py` (Python standard library only, deterministic) validates the sealed gate — UTF-8, 1–160 characters, a single clean line, at most 25 words, exactly one sentence, opening on the star verdict and naming the smoke-alarm scene — then writes exactly that sentence to `/output/entry.txt` with no trailing newline.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
