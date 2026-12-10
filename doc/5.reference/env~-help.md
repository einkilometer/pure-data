# env~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/env~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/env~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/env~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 41 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

- envelope follower
creation arguments:
The analysis is "Hanning" (raised cosine) windowed., f 67
The optional creation arguments are the analysis window size in samples , and the period (the number of samples between analyses). The latter should normally be a multiple of the DSP block size , although this isn't enforced., f 67
signal -
- envelope follower
signal to be analyzed., f 27
float - RMS envelope in dB., f 35
1) float - window size in samples (default 1024).
2) float -
period in samples per analysis (default halft the window size)., f 38
<= click
- window size in samples (1024 default)
- period in samples per analysis (window/2 default)
<-- set peak-to-peak amplitude here in dB., f 21
<-- the output is RMS amplitude which (for a sinusoid) is about 3 dB below peak-to-peak amplitude., f 54
<-- see also [vu]
updated for Pd version 0.4
DSP on/off
The [env~] object takes a signal and outputs its RMS amplitude in dB (with 1 normalized to 100 dB.) Output is bounded below by zero., f 67
see also:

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

osc~ 400
└─▶ *~  (inlet 0: Signal)
    └─▶ env~ 16384 8192  (inlet 0: Signal)
        └─▶ floatatom  (inlet 0: Wert)
            └─▶ - 100  (inlet 0: Wert (heiß))
                └─▶ vu 15 120 empty empty -1 -8 0 10 #404040 #000000 1 0  (inlet 0: Pegel)

floatatom [0–100]
└─▶ dbtorms  (inlet 0: dB)
    └─▶ *~  (inlet 1: Faktor)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `8 0 0 0 - - - 0`
- `env~` ×2
- `osc~ 400`
- `*~`
- `5 0 100 0 - - - 0`
- `dbtorms`
- `env~ 16384 8192`
- `\; pd dsp \$1`
- `vu 15 120 empty empty -1 -8 0 10 #404040 #000000 1 0`
- `- 100`
- `cnv 1 535 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 480 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 480 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 480 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 480 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `set-dsp-tgl`
- `sigmund~`

