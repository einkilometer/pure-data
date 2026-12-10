# defer

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer.pd.txt#L1>

_13 Objekte · 13 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet data
└─▶ pipe  (inlet 0: Wert (heiß))
    └─▶ outlet  (inlet 0: Wert)

inlet bpm
└─▶ floatatom #5  (inlet 0: Wert)
    └─▶ expr 60 / $f1 * 1000 * $f2  (inlet 0: variabler Eingang 1)
        └─▶ pipe  (inlet 1: Verzögerung in ms)

inlet numBeats
└─▶ floatatom #6  (inlet 0: Wert)
    ├─▶ expr 60 / $f1 * 1000 * $f2  (inlet 1: variabler Eingang 2)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        └─▶ floatatom #5  (inlet 0: Wert)

loadbang #8
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #5  (inlet 0: Wert)

loadbang #9
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #6  (inlet 0: Wert)
```

