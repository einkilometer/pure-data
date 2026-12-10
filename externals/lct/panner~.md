# panner~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~.pd.txt#L1>

_23 Objekte · 23 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

<-- Range: 0-.25

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet~ signal
├─▶ *~ #2  (inlet 0: Signal)
│   └─▶ outlet~ left  (inlet 0: Audiosignal)
└─▶ *~ #3  (inlet 0: Signal)
    └─▶ outlet~ right  (inlet 0: Audiosignal)

inlet control
└─▶ / 4  (inlet 0: Wert (heiß))
    └─▶ floatatom [0–1]  (inlet 0: Wert)
        ├─▶ + 0.75  (inlet 0: Wert (heiß))
        │   └─▶ msg „\$1 10“ #11  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ line~ #10  (inlet 0: Zielwert)
        │           └─▶ cos~ #7  (inlet 0: Phasenindex)
        │               └─▶ *~ #3  (inlet 1: Faktor)
        └─▶ msg „\$1 10“ #13  (inlet 0: Bang löst Ausgabe aus)
            └─▶ line~ #12  (inlet 0: Zielwert)
                └─▶ cos~ #6  (inlet 0: Phasenindex)
                    └─▶ *~ #2  (inlet 1: Faktor)

loadbang
└─▶ t b b  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ clip 0 1  (inlet 0: Wert)
    │       └─▶ sel 0  (inlet 0: Wert)
    │           └─▶ floatatom  (inlet 0: Wert)
    │               └─▶ / 4  (inlet 0: Wert (heiß))
    └─▶ msg „0.5“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom  (inlet 0: Wert)
```

