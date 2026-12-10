# echo~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~-help.pd.txt#L1>

_15 Objekte · 17 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Automate echo
Stereo audio feddback delay line

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ metro 500  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ rand 36 4 24 48  (inlet 0: Bang)
        ├─▶ * 2  (inlet 0: Wert (heiß))
        │   └─▶ polyfm~, f 10  (inlet 1: Velocity)
        │       ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │       ├─▶ echo~ 125 0.35 0.6  (inlet 0: Signal)
        │       │   ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │       │   └─▶ out~ 0.1  (inlet 1: Volume)
        │       ├─▶ out~ 0.1  (inlet 1: Volume)
        │       └─▶ echo~ 125 0.35 0.6  (inlet 1: Verzögerung)
        └─▶ polyfm~, f 10  (inlet 0: Pitch (Inlet 1))

floatatom „Level“ [0–1]
└─▶ echo~ 125 0.35 0.6  (inlet 3)

floatatom „Feedback“ [0–1]
└─▶ echo~ 125 0.35 0.6  (inlet 4)

msg „1450 2000“
└─▶ line  (inlet 0: Zielwert)
    └─▶ floatatom „Time“  (inlet 0: Wert)
        └─▶ echo~ 125 0.35 0.6  (inlet 2: Rückkopplung)

msg „100 5000“
└─▶ line  (inlet 0: Zielwert)
```

