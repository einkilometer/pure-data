# gain~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~.pd.txt#L1>

_21 Objekte · 22 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet~ #0
└─▶ *~ 1 #5  (inlet 0: Signal)
    └─▶ clip~ -1 1 #19  (inlet 0: Signal)
        └─▶ outlet~ #2  (inlet 0: Audiosignal)

inlet~ #1
└─▶ *~ 1 #6  (inlet 0: Signal)
    └─▶ clip~ -1 1 #20  (inlet 0: Signal)
        └─▶ outlet~ #3  (inlet 0: Audiosignal)

inlet level
└─▶ clip 0 1000  (inlet 0: Wert)
    └─▶ expr if($f1 < 1 , pow($f1 , 2) , $f1)  (inlet 0: variabler Eingang 1)
        ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ msg „\$1 20“  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ line 0 1  (inlet 0: Zielwert)
        │           └─▶ floatatom  (inlet 0: Wert)
        │               ├─▶ *~ 1 #6  (inlet 1: Faktor)
        │               └─▶ *~ 1 #5  (inlet 1: Faktor)
        └─▶ floatatom  (inlet 0: Wert)

inlet mute
└─▶ sel 1  (inlet 0: Wert)
    ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ msg „\$1 20“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        └─▶ f  (inlet 0: setzen und ausgeben (heiß))

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 0 1000  (inlet 0: Wert)
```

