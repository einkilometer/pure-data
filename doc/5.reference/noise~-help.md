# noise~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/noise~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/noise~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/noise~-help.pd.txt#L1>

_53 Objekte · 24 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

- uniformly distributed white noise
seed message to re-seed (so you can get exactly repeatable samples), f 35
updated for Pd version 0.48-2
- uniformly distributed white noise
seed <float> - set seed for random number generator.
signal - white noise signal (in the range from -1 to 1).
NONE, f 26
<= click
[noise~] outputs white noise from a pseudo-random number generator at the audio rate (with output from -1 to 1)., f 57
see also:
Seeds are kept locally , which means that if two [noise~] objects are seeded the same they will have the same output. Conversely , you can seed the same [noise~] object twice with the same seed to repeat the output., f 52
If you don't supply a seed each [noise~] object gets its own seed. The example below uses [samphold~] to get random values from [noise~] at a fixed rate., f 52
see also:
Pseudo random number generators aren't true random number generators. Instead , an algorithm is used to provide a sequence of numbers that seems random. The same sequence can be reproduced if you set a "seed" value , which can be any integer number., f 52
DSP on/off
see -->
WARNING: Nothing is known about the quality of this pseudo random number generator. It isn't any standard one!, f 60

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „seed 123“
├─▶ noise~ #0  (inlet 0: Seed (Nachricht))
│   ├─▶ print~  (inlet 0: Signal)
│   └─▶ output~  (inlet 0: Signal)
└─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ print~  (inlet 0: Signal)
```

