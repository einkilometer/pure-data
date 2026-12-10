# direct

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct.pd.txt#L1>

_17 Objekte · 14 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Init route
Next route val
Number Data in

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #3
└─▶ t b f  (inlet 0: Wert)
    ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       └─▶ route 0 1 2 3  (inlet 0: Liste)
    │           ├─▶ outlet #6  (inlet 0: Wert)
    │           ├─▶ outlet #13  (inlet 0: Wert)
    │           ├─▶ outlet #7  (inlet 0: Wert)
    │           └─▶ outlet #8  (inlet 0: Wert)
    └─▶ int  (inlet 0: setzen und ausgeben (heiß))
        └─▶ pack  (inlet 1: Wert 2 (kalt))

inlet #4
└─▶ clip 0 3  (inlet 0: Wert)
    └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 0 3  (inlet 0: Wert)
```

