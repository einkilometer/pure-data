# panner~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~-help.pd.txt#L1>

_5 Objekte · 5 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

osc~ 220
└─▶ panner~ 0.5  (inlet 0: Signal)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

floatatom „Pan_position_(0.0_-_1.0)“ [0–1]
└─▶ panner~ 0.5  (inlet 1: Position 0..1)

floatatom „Volume_(0.0_-_1.0)“ [0–1]
└─▶ out~ 0.1  (inlet 2)
```

