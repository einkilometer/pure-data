# euclid

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid.pd.txt#L1>

_44 Objekte · 48 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet step
└─▶ route bang float  (inlet 0: Liste)
    ├─▶ f #30  (inlet 0: setzen und ausgeben (heiß))
    │   ├─▶ + 1  (inlet 0: Wert (heiß))
    │   │   └─▶ f #30  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   └─▶ % 16 #9  (inlet 0: Wert (heiß))
    │       ├─▶ t f f  (inlet 0: Wert)
    │       │   ├─▶ +  (inlet 0: Wert (heiß))
    │       │   │   └─▶ * 1  (inlet 0: Wert (heiß))
    │       │   │       └─▶ % 16 #10  (inlet 0: Wert (heiß))
    │       │   │           ├─▶ floatatom #40  (inlet 0: Wert)
    │       │   │           └─▶ < 1  (inlet 0: Wert (heiß))
    │       │   └─▶ f #7  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │       │       └─▶ outlet #13  (inlet 0: Wert)
    │       └─▶ floatatom #36  (inlet 0: Wert)
    └─▶ max 0 #37  (inlet 0: Wert (heiß))
        └─▶ % 16 #9  (inlet 0: Wert (heiß))

inlet #12
└─▶ sel 0 #16  (inlet 0: Wert)
    └─▶ max 1 #22  (inlet 0: Wert (heiß))
        └─▶ int #23  (inlet 0: setzen und ausgeben (heiß))
            └─▶ floatatom „Bar_len“ [0–100]  (inlet 0: Wert)
                ├─▶ % 16 #9  (inlet 1: Teiler (kalt))
                └─▶ % 16 #10  (inlet 1: Teiler (kalt))

loadbang #15
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ sel 0 #16  (inlet 0: Wert)

inlet #18
└─▶ sel 0 #20  (inlet 0: Wert)
    └─▶ max 1 #24  (inlet 0: Wert (heiß))
        └─▶ int #25  (inlet 0: setzen und ausgeben (heiß))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

