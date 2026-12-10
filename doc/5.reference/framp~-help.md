# framp~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/framp~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/framp~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/framp~-help.pd.txt#L1>

_45 Objekte · 15 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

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

