# out~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~.pd.txt#L1>

_48 Objekte · 51 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Volume
Left
Right
Rev level

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet~ #1
└─▶ *~ #13  (inlet 0: Signal)
    ├─▶ *~ #26  (inlet 0: Signal)
    │   └─▶ dac~  (inlet 0: linkes Signal)
    └─▶ lop~ 7000 #40  (inlet 0: Signal)
        └─▶ rev3~ 90 75 3000 30  (inlet 0: Signal)
            ├─▶ hip~ 300 #15  (inlet 0: Signal)
            │   └─▶ dac~  (inlet 0: linkes Signal)
            └─▶ hip~ 300 #14  (inlet 0: Signal)
                └─▶ dac~  (inlet 1: rechtes Signal)

inlet #2
└─▶ * 0.95  (inlet 0: Wert (heiß))
    └─▶ clip 0 1  (inlet 0: Wert)
        └─▶ pow 2  (inlet 0: Basis (heiß))
            ├─▶ floatatom #34  (inlet 0: Wert)
            └─▶ pack 0 10  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                └─▶ line~  (inlet 0: Zielwert)
                    ├─▶ *~ #12  (inlet 1: Faktor)
                    │   ├─▶ *~ #27  (inlet 0: Signal)
                    │   │   └─▶ dac~  (inlet 1: rechtes Signal)
                    │   └─▶ lop~ 7000 #41  (inlet 0: Signal)
                    │       └─▶ rev3~ 90 75 3000 30  (inlet 1: Raumgröße)
                    └─▶ *~ #13  (inlet 1: Faktor)

inlet #4
└─▶ floatatom [0–100]  (inlet 0: Wert)
    └─▶ clip 0 100  (inlet 0: Wert)
        └─▶ / 100  (inlet 0: Wert (heiß))
            └─▶ pow 0.2  (inlet 0: Basis (heiß))
                ├─▶ * 100  (inlet 0: Wert (heiß))
                │   ├─▶ rev3~ 90 75 3000 30  (inlet 2: Dämpfung)
                │   └─▶ floatatom #25  (inlet 0: Wert)
                └─▶ expr 1 - $f1 / 3  (inlet 0: variabler Eingang 1)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

