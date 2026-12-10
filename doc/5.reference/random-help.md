# random-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/random-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/random-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/random-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 54 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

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

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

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

## Objekte

- `5 0 0 0 - - - 0`
- `4 0 0 0 - - - 0` ×3
- `seed 123`
- `random` ×2
- `expr`
- `cnv 1 500 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `random 5`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×3
- `print random` ×3
- `noise~`
- `array random`
- `seed 1.54312e+07` ×2
- `random 10` ×2
- `5 1 100 0 - - - 0`

