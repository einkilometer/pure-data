# snapshot~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snapshot~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snapshot~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snapshot~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 55 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

- convert a signal to a number on demand
signal in to take snapshots of
A 'set' message is provided for the (rare) situations where you might make a known change to the signal input , and then read snapshot's value before any ensuing signal computation., f 81
0.1 Hz cosine wave
bang -
NONE, f 9
convert a signal to a float., f 46
float/list - the converted signal(s) at every bang., f 54
- convert a signal connection to a numbers on demand
set <list> -
set a float value for each channel the next DSP block.
<= click
see also:
<-- take one snapshot
In the example below , a [snapshot~] object prints out the values of a low frequency cosine wave every time it is sent a bang message., f 83
This output updates each time bang is clicked above, f 26
<-- set value (which is reset next DSP block)
DSP on/off
mutichannel signal support:, f 20
DSP on/off
The object has support for multichannel connections , in which case it outputs a list of floats for each channel input., f 40
the set message also takes floats for each input channel, f 21
you can use [metro] for conversion at a constant rate, f 25
The [snapshot~] object takes a signal and converts it to a control value whenever it receives a bang in its left inlet. This object is particularly useful for monitoring outputs and has support for multichannel connections., f 81
updated for Pd version 0.56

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

osc~ 0.1
└─▶ snapshot~ #0  (inlet 0: Signal)
    └─▶ floatatom  (inlet 0: Wert)

msg „set 5 , bang“
└─▶ snapshot~ #0  (inlet 0: Signal)

bng
└─▶ snapshot~ #0  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `snapshot~` ×4
- `osc~ 0.1`
- `7 0 0 0 - - - 0`
- `set 5 \, bang`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 610 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `sig~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `\; pd dsp \$1` ×2
- `set-dsp-tgl` ×2
- `snake~ in 2`
- `noise~`
- `20 0 0 0 - - - 0`
- `set 4 5 \, bang`
- `metro 250`
- `osc~ 0.01`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `print~`

