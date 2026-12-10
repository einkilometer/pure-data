# modrand

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand.pd.txt#L1>

_16 Objekte · 16 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #4
└─▶ mod 1  (inlet 0: Wert (heiß))
    └─▶ sel 0  (inlet 0: Wert)
        └─▶ random 1  (inlet 0: Bang (heiß))
            └─▶ sel 0 1 2 3  (inlet 0: Wert)
                ├─▶ outlet #2  (inlet 0: Wert)
                ├─▶ outlet #3  (inlet 0: Wert)
                ├─▶ outlet #7  (inlet 0: Wert)
                └─▶ outlet #8  (inlet 0: Wert)

inlet #5
└─▶ max 1  (inlet 0: Wert (heiß))
    └─▶ mod 1  (inlet 1: Teiler (kalt))

inlet #6
└─▶ clip 1 4  (inlet 0: Wert)
    └─▶ random 1  (inlet 1: Bereich N (kalt))

loadbang
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ max 1  (inlet 0: Wert (heiß))
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 1 4  (inlet 0: Wert)
```

