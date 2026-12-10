# drums~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~.pd.txt#L1>

_89 Objekte · 92 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

kick
Snare
Hats closed
K level 0-127
S level 0-127
H level 0-127

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #6
└─▶ + 0.5  (inlet 0: Wert (heiß))
    └─▶ int  (inlet 0: setzen und ausgeben (heiß))
        └─▶ sel 36 38 42  (inlet 0: Wert)
            ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
            │   ├─▶ msg „150 1 , 50 70 5“  (inlet 0: Bang löst Ausgabe aus)
            │   │   └─▶ vline~ #1  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
            │   │       └─▶ osc~  (inlet 0: Frequenz)
            │   │           └─▶ *~ #3  (inlet 0: Signal)
            │   └─▶ f #18  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 10 #8  (inlet 0: Wert (heiß))
            │           ├─▶ * #9  (inlet 1: Faktor (kalt))
            │           │   └─▶ / 100 #10  (inlet 0: Wert (heiß))
            │           └─▶ * #9  (inlet 0: Wert (heiß))
            ├─▶ bng #34  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ f #35  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 10 #28  (inlet 0: Wert (heiß))
            │           ├─▶ * #29  (inlet 1: Faktor (kalt))
            │           │   └─▶ / 100 #30  (inlet 0: Wert (heiß))
            │           └─▶ * #29  (inlet 0: Wert (heiß))
            ├─▶ bng #51  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ f #52  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 10 #48  (inlet 0: Wert (heiß))
            │           ├─▶ * #49  (inlet 1: Faktor (kalt))
            │           │   └─▶ / 100 #50  (inlet 0: Wert (heiß))
            │           └─▶ * #49  (inlet 0: Wert (heiß))

loadbang #12
└─▶ t b b #14  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #15  (inlet 0: Wert)
    │       └─▶ floatatom #17  (inlet 0: Wert)
    │           └─▶ f #18  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

