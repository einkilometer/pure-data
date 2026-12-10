# random-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/random-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/random-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/random-help.pd.txt#L1>

_54 Objekte · 14 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

argument to initialize the range
- pseudo random integers
see also:
- pseudo random integers.
bang - generate a random integer number., f 60
set a seed value for repeatable random numbers., f 53
float - set the range., f 49
float - the generated random number., f 49
1) float - initial range value (default 1)., f 49
seed <float> -
float - set the range and output a random value., f 61
<= click
set the seed , see -->
WARNING: Nothing is known about the quality of this pseudo random number generator. It isn't any standard one!, f 60
If you don't supply a seed each [random] object gets its own seed., f 52
Seeds are kept locally , which means that if two [random] objects are seeded the same they will have the same output. Conversely , you can seed the same [random] object twice with the same seed to repeat the output., f 52
Pseudo random number generators aren't true random number generators. Instead , an algorithm is used to provide a sequence of numbers that seems random. The same sequence can be reproduced if you set a "seed" value , which can be any integer number., f 52
[random] outputs pseudo random integers from 0 to N-1 where N is the creation argument (5 in the example below.) You can specify a seed if you wish in order reproduce the sequence.
bang to output a random number
number to set range and output
inlet to set the range
updated for Pd version 0.56-0

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #0
└─▶ random 5  (inlet 1: Bereich N (kalt))
    └─▶ floatatom #1  (inlet 0: Wert)
        └─▶ print random  (inlet 0: beliebige Nachricht)

msg „seed 123“
└─▶ random 5  (inlet 0: Bang (heiß))

bng
└─▶ random 5  (inlet 0: Bang (heiß))

floatatom [1–100]
└─▶ random 5  (inlet 0: Bang (heiß))
```

