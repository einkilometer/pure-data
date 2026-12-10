# echo~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~.pd.txt#L1>

_46 Objekte · 51 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Delay Time
Delay Level
delay feedback
audio in left
audio in right

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #2
├─▶ clip 0 2000 #28  (inlet 0: Wert)
│   └─▶ msg „\$1 100“ #11  (inlet 0: Bang löst Ausgabe aus)
│       └─▶ line~ #10  (inlet 0: Zielwert)
│           └─▶ vd~ \$0-bufferL 250  (inlet 0: Verzögerungszeit (Signal))
│               ├─▶ *~ -0.25 #8  (inlet 0: Signal)
│               │   └─▶ delwrite~ \$0-bufferL 2000  (inlet 0: Signal)
│               └─▶ *~ 0.1 #7  (inlet 0: Signal)
│                   └─▶ outlet~ #9  (inlet 0: Audiosignal)
└─▶ clip 0 2000 #38  (inlet 0: Wert)
    └─▶ msg „\$1 100“ #36  (inlet 0: Bang löst Ausgabe aus)
        └─▶ line~ #35  (inlet 0: Zielwert)
            └─▶ vd~ \$0-bufferR 250  (inlet 0: Verzögerungszeit (Signal))
                ├─▶ *~ -0.25 #33  (inlet 0: Signal)
                │   └─▶ delwrite~ \$0-bufferR 2000  (inlet 0: Signal)
                └─▶ *~ 0.1 #32  (inlet 0: Signal)
                    └─▶ outlet~ #34  (inlet 0: Audiosignal)

inlet #3
├─▶ clip 0 1 #22  (inlet 0: Wert)
│   └─▶ *~ 0.1 #7  (inlet 1: Faktor)
└─▶ clip 0 1 #37  (inlet 0: Wert)
    └─▶ *~ 0.1 #32  (inlet 1: Faktor)

inlet~ #5
├─▶ outlet~ #9  (inlet 0: Audiosignal)
└─▶ delwrite~ \$0-bufferL 2000  (inlet 0: Signal)

inlet #6
└─▶ clip 0 0.95  (inlet 0: Wert)
    └─▶ * -1  (inlet 0: Wert (heiß))
        ├─▶ *~ -0.25 #8  (inlet 1: Faktor)
        └─▶ *~ -0.25 #33  (inlet 1: Faktor)

loadbang
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

