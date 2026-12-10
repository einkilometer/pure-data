# clip~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clip~-help.pd.txt#L1>

_76 Objekte · 29 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

inlets to reset clip range
creation arguments initialize clip range
see also:
float - set lower limit., f 49
float - set upper limit., f 49
1) float - initial lower limit (default 0)., f 49
2) float - initial upper limit (default 0)., f 49
- restrict signal(s) between two limits.
signal(s) - signal value(s) to clip., f 50
signal(s) - the clipped signal(s)., f 49
<= click
- restrict a signal between two limits
lower
upper
The [clip~] object passes its signal input to its output , clipping it to lie between two limits., f 50
DSP on/off
[clip~] works with multichannel signals , where the operation is performed in all existing channels., f 41
DSP on/off
Note you can also implement [clip~] by combining [min~] and [max~]. This way you can provide signals not only to provide minimum and maximum clip values but they can also be multichannel signals., f 37
mutichannel signal support ----------->, f 20
updated for Pd version 0.54

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom [-1–1] #4
└─▶ clip~ -0.5 0.5  (inlet 1: untere Grenze)
    └─▶ tabwrite~ clip  (inlet 0: Start-Bang)

loadbang
└─▶ metro 500  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ clip  (inlet 0: Start-Bang)

floatatom [-1–1] #17
└─▶ clip~ -0.5 0.5  (inlet 2: obere Grenze)

osc~ 500
└─▶ clip~ -0.5 0.5  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

