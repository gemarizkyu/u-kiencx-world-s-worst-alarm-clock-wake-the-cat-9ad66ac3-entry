# World's Worst Alarm Clock: Wake the Cat

[![make.fun · u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![rank](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/gemarizkyu/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3-entry/rank.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)
[![reward](https://make.fun/badge/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3/gemarizkyu/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3-entry/reward.svg)](https://make.fun/bounty/u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-world-s-worst-alarm-clock-wake-the-cat-9ad66ac3)

A small deterministic Python program built for make.fun's "World's
Worst Alarm Clock: Wake the Cat" bounty. Running it writes one
caption-free funny image to `entry.png`: a hopeless twin-bell alarm
clock in total meltdown — bells ringing, springs popping, screaming
through a megaphone and banging a tiny drum from a wobbly stack of
pillows — while a fat orange cat sleeps blissfully on its back in
its round bed, sleep mask on, one paw resting on the clock,
dreaming of fish. The joke needs no words, and the picture has
none: no text, letters, or numbers anywhere.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The output is a 1024×1024 image, about 310 KB, under the 1 MiB gate.

## Why the gag reads instantly

Effort versus indifference is the whole joke, and it is staged in
one glance: the clock throws its entire body into the attempt —
megaphone at the cat's ear, drum, sweat, tears, spinning springs —
while the cat's belly-up sprawl, pushed-up sleep mask, and fish
dream bubbles say the alarm has already lost. The cat's paw resting
on the clock sells the snooze-button defeat without a single word.

## Determinism

The program copies the same fixed image on every run: no
randomness, no network access, no clock, no model calls. Two runs
produce byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6?ref=yyra59b6)</sub>
