# randchord

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord.pd.txt#L1>

_64 Objekte · 96 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet gen
└─▶ bng #17  (inlet 0: beliebige Nachricht → Bang)
    └─▶ t b b #24  (inlet 0: Wert)
        ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)
        │   └─▶ array get \$0-array  (inlet 0)
        │       └─▶ outlet list  (inlet 0: Wert)
        └─▶ f 4  (inlet 0: setzen und ausgeben (heiß))
            ├─▶ t f b  (inlet 0: Wert)
            │   ├─▶ until  (inlet 0: Anzahl)
            │   │   └─▶ t b b #2  (inlet 0: Wert)
            │   │       ├─▶ random 12  (inlet 0: Bang (heiß))
            │   │       │   └─▶ + 60  (inlet 0: Wert (heiß))
            │   │       └─▶ f  (inlet 0: setzen und ausgeben (heiß))
            │   │           ├─▶ + 1  (inlet 0: Wert (heiß))
            │   │           └─▶ array set \$0-array  (inlet 1)
            │   └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
            │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ array size \$0-array  (inlet 0)

loadbang #19
└─▶ t b b #23  (inlet 0: Wert)
    ├─▶ f 4  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #18  (inlet 0: Wert)
    │       └─▶ floatatom #20  (inlet 0: Wert)
    │           ├─▶ array size \$0-array  (inlet 0)
    │           └─▶ f 4  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #11  (inlet 0: Wert)
    │       └─▶ floatatom #12  (inlet 0: Wert)
    │           └─▶ + 60  (inlet 1: Summand (kalt))
    │               └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 0: Pitch)
    │                   └─▶ array set \$0-array  (inlet 0)
    └─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

