# samphold~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samphold~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samphold~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/samphold~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 66 |
| Verbindungen | 24 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

- sample and hold unit
set output to a number
updated for Pd version 0.39
Sampling random values from noise at a frequency of 1Hz., f 28
restart cycle, f 7
<-- sample signal
<-- control signal
reset to default 1e+20 to force the next sample, f 24
reset previous value for control inlet, f 20
signal -
signal -
set <float> -
- sample and hold unit
input to be sampled., f 49
reset <float> -
set output value., f 49
set last value of right inlet., f 49
reset -
NONE, f 5
signal - sampled and held signal.
control signal (triggers when smaller than previous)
set last value of right inlet to infinity (forces output).
<= click
The [samphold~] object samples its left input whenever its right input decreases in value - as a [phasor~] does each period , so it was designed to be triggered by [phasor~]. Both inputs are audio signals., f 69
The "set" message sets the output value (which gets updated normally afterwards.) The "reset" message causes [samphold~] to act as if the given value were the most recent value of the control (right) input. Use this , for example , if you reset the incoming [phasor~] but don't want the jump reflected in the output as in the example below to the right. Plain "reset" is equivalent to "reset infinity" which forces the next input to be sampled., f 69
see also:
DSP on/off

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

floatatom #8
└─▶ sig~ #6  (inlet 0: Zahl)
    └─▶ samphold~ #5  (inlet 0: Signal)
        └─▶ snapshot~ #0  (inlet 0: Signal)
            └─▶ floatatom #1  (inlet 0: Wert)

msg „set 34“
└─▶ samphold~ #5  (inlet 0: Signal)

msg „reset“
└─▶ samphold~ #5  (inlet 0: Signal)

msg „reset 10“
└─▶ samphold~ #5  (inlet 0: Signal)

loadbang #15
└─▶ metro 100 #2  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ snapshot~ #0  (inlet 0: Signal)

noise~ #17
└─▶ samphold~ #18  (inlet 0: Signal)
    └─▶ snapshot~ #19  (inlet 0: Signal)
        └─▶ floatatom #20  (inlet 0: Wert)

loadbang #22
└─▶ metro 100 #21  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ snapshot~ #19  (inlet 0: Signal)

bng
├─▶ msg „0“ #23  (inlet 0: Bang löst Ausgabe aus)
│   └─▶ phasor~ 1  (inlet 1)
│       └─▶ samphold~ #18  (inlet 1: Trigger-Signal)
└─▶ msg „reset 0“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ samphold~ #18  (inlet 0: Signal)

msg „1“
└─▶ floatatom #9  (inlet 0: Wert)
    └─▶ sig~ #7  (inlet 0: Zahl)
        └─▶ samphold~ #5  (inlet 1: Trigger-Signal)

msg „0“ #29
└─▶ floatatom #9  (inlet 0: Wert)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `snapshot~` ×2
- `6 0 0 0 - - - 0`
- `metro 100` ×2
- `samphold~` ×4
- `sig~` ×2
- `5 0 0 0 - - - 0`
- `3 0 0 0 - - - 0`
- `set 34`
- `reset`
- `reset 10`
- `loadbang` ×2
- `phasor~ 1`
- `noise~` ×2
- `10 0 0 0 - - - 0`
- `0` ×2
- `reset 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `1`
- `cnv 5 590 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 590 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 590 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 590 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 590 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 590 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `phasor~`
- `\; pd dsp \$1`
- `set-dsp-tgl`

