# noise~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/noise~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/noise~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/noise~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 53 |
| Verbindungen | 24 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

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

msg „seed 123“
├─▶ noise~ #0  (inlet 0: Seed (Nachricht))
│   ├─▶ print~  (inlet 0: Signal)
│   └─▶ output~  (inlet 0: Signal)
└─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ print~  (inlet 0: Signal)
```

## Objekte

- `noise~` ×5
- `print~`
- `seed 123`
- `output~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `declare -stdpath ./`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `random`
- `expr~`
- `array random`
- `seed 1.54312e+07`
- `phasor~ 1`
- `samphold~` ×3
- `snapshot~` ×2
- `10 0 0 0 - - - 0` ×2
- `metro 100`
- `loadbang`
- `0`
- `seed 7.31594e+08`
- `\; pd dsp \$1`
- `set-dsp-tgl`

