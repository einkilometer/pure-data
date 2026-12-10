# quant

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant.pd.txt#L1>

_101 Objekte · 124 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

List
Compare number to those in a list - return boolean result
Andrew R. Brown - byron bay , 2017
test
Quantise a number to a list of numbers (range within 0-12)
List
empty list
Andrew R. Brown , byron bay , 2017 , updated 2021

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet pitch
└─▶ int  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #4  (inlet 0: Wert)
        └─▶ f #9  (inlet 0: setzen und ausgeben (heiß))
            ├─▶ - 1  (inlet 0: Wert (heiß))
            │   └─▶ f #9  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ t f f  (inlet 0: Wert)
                ├─▶ % 12  (inlet 0: Wert (heiß))
                │   └─▶ Unterpatch #3  (inlet 0: je nach Inhalt)
                │       └─▶ sel 1  (inlet 0: Wert)
                │           ├─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)
                │           └─▶ bng #7  (inlet 0: beliebige Nachricht → Bang)
                └─▶ f #11  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                    └─▶ floatatom #12  (inlet 0: Wert)
                        └─▶ outlet  (inlet 0: Wert)

inlet scale
└─▶ Unterpatch #16  (inlet 0: je nach Inhalt)
    └─▶ t b a  (inlet 0: Wert)
        ├─▶ bng #19  (inlet 0: beliebige Nachricht → Bang)
        │   └─▶ msg „0 2 4 5 7 9 0 0 0 0 0 0“ #17  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ Unterpatch #3  (inlet 1)
        └─▶ msg „0 2 4 5 7 9 0 0 0 0 0 0“ #17  (inlet 0: Bang löst Ausgabe aus)

msg „60 62 64 65 67“
└─▶ Unterpatch #16  (inlet 0: je nach Inhalt)

loadbang
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 1: Wert 2 (kalt))
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)
│           └─▶ msg „0 2 4 5 7 9 0 0 0 0 0 0“ #36  (inlet 0: Bang löst Ausgabe aus)
│               └─▶ Unterpatch #16  (inlet 0: je nach Inhalt)
├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

