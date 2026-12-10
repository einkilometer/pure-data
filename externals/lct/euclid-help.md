# euclid-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid-help.pd.txt#L1>

_21 Objekte · 14 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Euclidean Rhythm Generator
Reset
Bang out
Step out
Send reset to align
all euclid and cycle objects

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 94 0.25  (inlet 0: Start/Stopp)
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
    └─▶ euclid 16 9 0  (inlet 0: Schritte)
        ├─▶ msg „1 10 , 0 200 10“  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │       └─▶ *~  (inlet 1: Faktor)
        │           ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │           └─▶ out~ 0.1  (inlet 1: Volume)
        └─▶ floatatom  (inlet 0: Wert)

osc~ 220
└─▶ *~  (inlet 0: Signal)

floatatom „Hits“ [0–100]
└─▶ euclid 16 9 0  (inlet 2: Reset)

floatatom „Seq“
└─▶ euclid 16 9 0  (inlet 1: Treffer)

floatatom „Rotation“ [0–16]
└─▶ euclid 16 9 0  (inlet 3)

bng #18
└─▶ s lct-cycle-reset  (inlet 0: Nachricht)
```

