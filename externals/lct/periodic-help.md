# periodic-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic-help.pd.txt#L1>

_20 Objekte · 14 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

range
centre
steps
Stepped simple harmonic motion
Count or bang

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 140 0.5  (inlet 0: Start/Stopp)
    └─▶ floatatom [0–15]  (inlet 0: Wert)
        ├─▶ periodic 16 60 24  (inlet 0: Bereich)
        │   ├─▶ floatatom #1  (inlet 0: Wert)
        │   │   └─▶ periodic 8 1 0.2  (inlet 2)
        │   │       └─▶ floatatom #4  (inlet 0: Wert)
        │   │           └─▶ array set array1  (inlet 0)
        │   └─▶ floatatom „Glide“  (inlet 0: Wert)
        ├─▶ mod 16  (inlet 0: Wert (heiß))
        │   └─▶ array set array1  (inlet 1)
        └─▶ periodic 8 1 0.2  (inlet 0: Bereich)

msg „84“
└─▶ periodic 16 60 24  (inlet 2)

msg „12“
└─▶ periodic 16 60 24  (inlet 3)

msg „8“
└─▶ periodic 16 60 24  (inlet 1: Mitte)
```

