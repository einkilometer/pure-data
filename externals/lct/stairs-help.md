# stairs-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pd.txt#L1>

_10 Objekte · 8 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

or

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom „start_val“
└─▶ ramp 16 0 10  (inlet 2)
    └─▶ floatatom  (inlet 0: Wert)

floatatom „end_val“
└─▶ ramp 16 0 10  (inlet 3)

floatatom „Step“
└─▶ ramp 16 0 10  (inlet 0: Zielwert)

bng „Reset“
└─▶ ramp 16 0 10  (inlet 5)

floatatom „Number_of_Steps“ [0–100]
└─▶ ramp 16 0 10  (inlet 1: Dauer in ms)

bng „Inc“
└─▶ ramp 16 0 10  (inlet 0: Zielwert)

floatatom „power“
└─▶ ramp 16 0 10  (inlet 4)
```

