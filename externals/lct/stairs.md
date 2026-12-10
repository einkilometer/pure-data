# stairs

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs.pd.txt#L1>

_52 Objekte · 67 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

power

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng
└─▶ route bang float  (inlet 0: Liste)
    ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │   ├─▶ floatatom „step“ [0–1000]  (inlet 0: Wert)
    │   │   └─▶ max 0  (inlet 0: Wert (heiß))
    │   │       └─▶ min #12  (inlet 0: Wert (heiß))
    │   │           └─▶ *  (inlet 0: Wert (heiß))
    │   │               └─▶ floatatom #7  (inlet 0: Wert)
    │   │                   └─▶ + #8  (inlet 0: Wert (heiß))
    │   └─▶ + 1  (inlet 0: Wert (heiß))
    │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

floatatom #20
└─▶ route bang float  (inlet 0: Liste)

inlet #28
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom „steps“ #26  (inlet 0: Wert)
        └─▶ t b b f  (inlet 0: Wert)
            ├─▶ floatatom „start“ #9  (inlet 0: Wert)
            │   ├─▶ - #0  (inlet 0: Wert (heiß))
            │   │   └─▶ floatatom „diff“  (inlet 0: Wert)
            │   │       ├─▶ * -1  (inlet 0: Wert (heiß))
            │   │       │   └─▶ /  (inlet 0: Wert (heiß))
            │   │       ├─▶ / 1  (inlet 1: Divisor (kalt))
            │   │       │   └─▶ pow 1  (inlet 0: Basis (heiß))
            │   │       └─▶ * 1  (inlet 1: Faktor (kalt))
            │   │           └─▶ + #42  (inlet 0: Wert (heiß))
            │   ├─▶ + #8  (inlet 1: Summand (kalt))
            │   │   └─▶ floatatom #10  (inlet 0: Wert)
            │   │       └─▶ - #38  (inlet 0: Wert (heiß))
            │   │           └─▶ / 1  (inlet 0: Wert (heiß))
            │   └─▶ min #43  (inlet 0: Wert (heiß))
            │       └─▶ floatatom #44  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

