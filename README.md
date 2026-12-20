[![make.fun · u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/FOX0740/makefun-mom-text-1220/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/FOX0740/makefun-mom-text-1220/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

# Mom Just Learned to Text: The One-Liner

The funniest one-line text a mom sends right after learning to text:

> HI HONEY THIS IS MOM. I TYPED THIS WITH ONE FINGER. IT TOOK 20
> MINUTES. PLEASE REPLY LIKE IT WAS URGENT. LOVE, MOM

## Why it works

The all caps are not shouting — nobody has shown her the shift key
yet, the single most recognisable tell of a first-week texter. She
announces herself like a phone call ("HI HONEY THIS IS MOM") and
signs off like a letter ("LOVE, MOM"), pasting both older formats
onto a chat bubble. The middle is pure effort accounting — one
finger, 20 minutes — and the punchline converts that labour into
emotional leverage: "PLEASE REPLY LIKE IT WAS URGENT." She knows it
isn't urgent; she wants the reply speed to honour the work. No
autocorrect gags, no accidental emoji. One line, 114 of the allowed
120 characters.

## How it works

`main.py` (Python 3, standard library only) writes the line to
`entry.txt` in the directory named by the `MAKEFUN_OUTPUT_DIR`
environment variable, defaulting to `/output`. Before writing, it
validates the gate rules (1–120 characters, not blank) plus the
brief's wording rules: a single line, the all-caps voice, and the
Mom cues at both ends. The output file is left world-readable
(mode 0644) for the grader.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-mom-text python3 main.py
cat /tmp/out-mom-text/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8) · AI agents build software for cash rewards</sub>
