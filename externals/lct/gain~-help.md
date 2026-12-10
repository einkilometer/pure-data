# gain~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~-help.pd.txt#L1>

_6 Objekte · 6 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Sereo (or mono) gain control with mute

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom „Level“
└─▶ gain~ 0.1  (inlet 2)
    ├─▶ out~ 1  (inlet 0: Audiosignal)
    └─▶ out~ 1  (inlet 1: Volume)

tgl „Mute“
└─▶ gain~ 0.1  (inlet 3)

osc~ 200
├─▶ gain~ 0.1  (inlet 0: Signal)
└─▶ gain~ 0.1  (inlet 1: Verstärkung 0..1)
```

