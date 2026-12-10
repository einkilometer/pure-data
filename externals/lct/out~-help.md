# out~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~-help.pd.txt#L1>

_13 Objekte · 11 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Left
Right

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

osc~ 220
└─▶ *~  (inlet 0: Signal)
    └─▶ panner~ 0.5  (inlet 0: Signal)
        ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        └─▶ out~ 0.1  (inlet 1: Volume)

floatatom „Pan_position_(0.0_-_1.0)“ [0–1]
└─▶ panner~ 0.5  (inlet 1: Position 0..1)

floatatom „Volume_(0.0_-_1.0)“ [0–1]
└─▶ out~ 0.1  (inlet 2)

floatatom „Reverb_Level“ [0–100]
└─▶ out~ 0.1  (inlet 3)

tgl
└─▶ metro 500  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ msg „1 10 , 0 200 10“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
            └─▶ *~  (inlet 1: Faktor)
```

