# randseq

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq.pd.txt#L1>

_58 Objekte · 68 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet numbOfSteps
└─▶ floatatom #28  (inlet 0: Wert)
    ├─▶ array size \$0-array  (inlet 0)
    ├─▶ f 16 #19  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   └─▶ t f b  (inlet 0: Wert)
    │       ├─▶ until #3  (inlet 0: Anzahl)
    │       │   └─▶ t b b #2  (inlet 0: Wert)
    │       │       ├─▶ random 12  (inlet 0: Bang (heiß))
    │       │       │   └─▶ + 0  (inlet 0: Wert (heiß))
    │       │       │       ├─▶ array set \$0-array  (inlet 0)
    │       │       │       └─▶ array set \$0-array2 #42  (inlet 0)
    │       │       └─▶ f #0  (inlet 0: setzen und ausgeben (heiß))
    │       │           ├─▶ + 1 #1  (inlet 0: Wert (heiß))
    │       │           │   └─▶ f #0  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │       │           ├─▶ array set \$0-array  (inlet 1)
    │       │           └─▶ array set \$0-array2 #42  (inlet 1)
    │       └─▶ msg „0“ #5  (inlet 0: Bang löst Ausgabe aus)
    │           └─▶ f #0  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ array size \$0-array2  (inlet 0)
    └─▶ f 16 #34  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ until #35  (inlet 0: Anzahl)
            └─▶ f #38  (inlet 0: setzen und ausgeben (heiß))
                ├─▶ + 1 #39  (inlet 0: Wert (heiß))
                │   └─▶ f #38  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                └─▶ t f f  (inlet 0: Wert)
                    ├─▶ array get \$0-array  (inlet 0)
                    │   ├─▶ floatatom #53  (inlet 0: Wert)
                    │   └─▶ * 1  (inlet 0: Wert (heiß))
                    │       ├─▶ floatatom #54  (inlet 0: Wert)
                    │       └─▶ array set \$0-array2 #43  (inlet 0)
                    └─▶ array set \$0-array2 #43  (inlet 1)

inlet rndRange
└─▶ max 0  (inlet 0: Wert (heiß))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

