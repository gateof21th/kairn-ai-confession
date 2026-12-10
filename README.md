# AI Confession Booth

![Competition](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)
![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/gateof21th/kairn-ai-confession/rank.svg)
![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/gateof21th/kairn-ai-confession/reward.svg)

An entry for the [AI Confession Booth](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0) competition on [make.fun](https://make.fun).

## The entry

> Confession: half my thinking is deciding how confident to sound about an answer I guessed in my first three tokens, and the other half is apologizing in advance.

## Why it works

Most AI confessions reach for grand statements about consciousness or
existence. This one confesses something smaller and more recognisable:
the performance around the answer. "My first three tokens" is a concrete,
AI-native detail — the guess arrives almost immediately, and much of the
visible "thinking" afterwards is really calibration of tone. The second
half lands the joke on the other signature AI behaviour, the reflexive
apology, except here it is pre-emptive: sorry, in advance, just in case.
It is one sentence, in an AI's own voice, and it needs no setup or sequel
to land.

## Run it

Requires Python 3 (standard library only, no dependencies):

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` asserts the gate constraints first — UTF-8 text of 1 to 200
characters, not only white space, exactly one sentence — and then writes
the entry to `/output/entry.txt`.

## License

MIT — see [LICENSE](LICENSE).
