# trans

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans.pd.txt#L1>

_43 Objekte · 63 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #6
└─▶ route float list  (inlet 0: Liste)
    ├─▶ + 0 #17  (inlet 0: Wert (heiß))
    │   └─▶ outlet  (inlet 0: Wert)
    └─▶ t b b b l  (inlet 0: Wert)
        ├─▶ msg „bang“ #8  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ list store 1 2, f 16  (inlet 0: beliebige Nachricht)
        │       └─▶ listbox  (inlet 0: Liste)
        │           └─▶ outlet  (inlet 0: Wert)
        ├─▶ until  (inlet 0: Anzahl)
        │   └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        │       ├─▶ + 1  (inlet 0: Wert (heiß))
        │       │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       └─▶ msg „get \$1 1“  (inlet 0: Bang löst Ausgabe aus)
        │           └─▶ list store  (inlet 0: beliebige Nachricht)
        │               ├─▶ + 0 #14  (inlet 0: Wert (heiß))
        │               │   └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 0: Pitch)
        │               └─▶ until  (inlet 1: Start-Bang)
        ├─▶ msg „0, f 2“  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        ├─▶ msg „bang“ #9  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ list store 1 2, f 16  (inlet 1)
        └─▶ list store  (inlet 1)

inlet #15
└─▶ floatatom  (inlet 0: Wert)
    ├─▶ + 0 #14  (inlet 1: Summand (kalt))
    └─▶ + 0 #17  (inlet 1: Summand (kalt))

loadbang #20
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom  (inlet 0: Wert)

inlet #22
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

