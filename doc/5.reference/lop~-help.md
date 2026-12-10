# lop~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/lop~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/lop~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/lop~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 49 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

see also:
The filter is initialized to cut off frequencies above 100 Hz., f 32
- unfriendly filters
signal - audio signal to be filtered.
clear - clear filter's memory., f 36
signal - filtered signal.
1) float - rolloff frequency in Hz (default 0).
float or signal - rolloff frequency.
- 1-pole low pass filter.
<= click
<-- set cutoff frequency
<-- reinitialize internal state
updated for Pd version 0.54
[lop~] is a one-pole low pass filter with a specified rolloff frequency. The left inlet is the incoming audio signal. The right inlet is the cutoff frequency in cycles per second and can take a signal or float - if a float is given as in the example below , a slightly faster algorithm is used., f 74
Here's an example using a signal input to control the cutoff frequency., f 25
- 1-pole low pass filter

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

msg „clear“
└─▶ lop~ 100  (inlet 0: Signal)
    └─▶ output~  (inlet 0: Signal)

noise~
└─▶ lop~ 100  (inlet 0: Signal)

hsl
└─▶ floatatom  (inlet 0: Wert)
    └─▶ lop~ 100  (inlet 1: Grenzfrequenz)
```

## Objekte

- `8 0 0 0 - - - 0`
- `lop~` ×3
- `clear`
- `hip~`
- `bp~`
- `vcf~`
- `bob~`
- `noise~` ×2
- `output~` ×2
- `lop~ 100`
- `biquad~`
- `slop~, f 7`
- `cpole~, f 7`
- `fexpr~`
- `cnv 1 560 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 450 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 450 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 450 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 450 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `hsl 169 18 100 5000 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `declare -stdpath ./`
- `*~ 1000`
- `+~ 1200`
- `osc~ 2`

