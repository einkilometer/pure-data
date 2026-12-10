# framp~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/framp~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/framp~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/framp~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 45 |
| Verbindungen | 15 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

frequency
in Hz.
- estimate frequency and amplitude of FFT components
frequency in bins (< 63)
updated for Pd version 0.47
NONE
signal - real part of FFT.
signal - imaginary part of FFT.
signal - estimated frequency of bin.
signal - estimated amplitude of bin.
- estimate frequency and amplitude of FFT.
<= click
<-- print analysis
[framp~] takes as input a rectangular-windowed FFT and outputs , for each FFT channel , the estimated amplitude and frequency of any component feeding that channel. A sinusoidal component should appear in four components (or three in the special case of a sinusoid exactly tuned to a bin.) Frequency output is in bins , i.e. , units of SR/N., f 50
The estimation is done according to the hop-1 trick described in Puckette&Brown , Accuracy of Frequency Estimates Using the Phase Vocoder , using a Hann window. A more sophisticated version of this technique is used in the [sigmund~] object., f 50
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

floatatom [0–63]
└─▶ t f b  (inlet 0: Wert)
    ├─▶ *  (inlet 0: Wert (heiß))
    │   └─▶ / 64  (inlet 0: Wert (heiß))
    │       └─▶ floatatom  (inlet 0: Wert)
    │           └─▶ osc~  (inlet 0: Frequenz)
    │               └─▶ rfft~  (inlet 0: Signal)
    │                   ├─▶ framp~ #8  (inlet 0: Signal)
    │                   │   ├─▶ print~ frequency  (inlet 0: Signal)
    │                   │   └─▶ print~ amplitude  (inlet 0: Signal)
    │                   └─▶ framp~ #8  (inlet 1)
    └─▶ samplerate~  (inlet 0)
        └─▶ *  (inlet 1: Faktor (kalt))

bng
├─▶ print~ frequency  (inlet 0: Signal)
└─▶ print~ amplitude  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `7 0 0 0 - - - 0`
- `5 0 63 0 - - - 0`
- `rfft~`
- `/ 64`
- `framp~` ×3
- `print~ frequency`
- `print~ amplitude`
- `osc~`
- `t f b`
- `samplerate~`
- `*`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `cnv 1 667 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 430 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 5 430 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 430 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 430 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 1 430 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 2 430 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `sigmund~`
- `\; pd dsp \$1`
- `set-dsp-tgl`

