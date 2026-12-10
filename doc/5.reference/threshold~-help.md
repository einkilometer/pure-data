# threshold~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/threshold~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/threshold~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/threshold~-help.pd.txt#L1>

_54 Objekte · 14 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

Arguments:
updated for Pd version 0.32
signal -
set <list> -
set different values for the 4 arguments., f 46
float -
nonzero sets internal state to "high" , "low" otherwise.
float - bang when receding below a rest threshold.
1) float - trigger threshold value., f 50
2) float - trigger debounce time in ms., f 50
4) float - rest debounce time in ms., f 50
3) float - rest threshold value., f 50
signal to analyze and trigger from., f 46
float - bang when reaching or exceeding a trigger threshold., f 63
- detect signal thresholds (schmitt trigger).
<= click
1 trigger threshold value, f 29
2 trigger debounce time in ms
3 rest threshold value, f 29
4 rest debounce time in ms, f 29
"set" to change the parameters
Float sets internal state: nonzero sets to "high" (above trigger threshold) and zero to "low" (below rest threshold). This forces a bang output depending on the incoming signal immediately (because the debounce period is ignored when setting the state)., f 52
[threshold~] monitors its input signal and outputs bangs when the signal reaches or exceeds a specified "trigger" value , and also when the signal recedes below a "rest" value - this is also known as a 'schmitt trigger'. You can specify debounce times in milliseconds for the [threshold~] to wait after the two event types before triggering again., f 73
- detect signal thresholds (schmitt trigger)
DSP on/off

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „set 1 100 0.1 100“
└─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)
    ├─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ print trigger  (inlet 0: beliebige Nachricht)
    └─▶ bng #27  (inlet 0: beliebige Nachricht → Bang)
        └─▶ print rest  (inlet 0: beliebige Nachricht)

msg „1“
└─▶ tgl #25  (inlet 0: 0/1)
    └─▶ threshold~ 1 100 0.1 100  (inlet 1: Schwelle)

msg „0“
└─▶ tgl #25  (inlet 0: 0/1)

msg „set 1 0 1 0“
└─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)

msg „set 10 2000 0 2000“
└─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)

tgl #24
└─▶ floatatom  (inlet 0: Wert)
    └─▶ sig~ 1  (inlet 0: Zahl)
        └─▶ threshold~ 1 100 0.1 100  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

