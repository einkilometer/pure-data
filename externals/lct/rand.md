# rand

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand.pd.txt#L1>

_67 Objekte · 81 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Linear
Gaussian
Walk
Low Lim
High Lim
Centre
Deviation
bang or int

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #0
└─▶ route bang float  (inlet 0: Liste)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    │   ├─▶ random 0 #10  (inlet 0: Bang (heiß))
    │   │   └─▶ * 0.01 #50  (inlet 0: Wert (heiß))
    │   │       └─▶ + #45  (inlet 0: Wert (heiß))
    │   │           └─▶ / 2  (inlet 0: Wert (heiß))
    │   │               └─▶ - #48  (inlet 0: Wert (heiß))
    │   │                   └─▶ floatatom #12  (inlet 0: Wert)
    │   ├─▶ random 0 #11  (inlet 0: Bang (heiß))
    │   │   └─▶ * 0.01 #49  (inlet 0: Wert (heiß))
    │   │       └─▶ + #45  (inlet 1: Summand (kalt))
    │   ├─▶ random #17  (inlet 0: Bang (heiß))
    │   │   └─▶ - #19  (inlet 0: Wert (heiß))
    │   │       └─▶ * 0.01 #59  (inlet 0: Wert (heiß))
    │   │           └─▶ t f b, f 6  (inlet 0: Wert)
    │   │               ├─▶ floatatom #22  (inlet 0: Wert)
    │   │               │   └─▶ + #20  (inlet 0: Wert (heiß))
    │   │               └─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │   │                   └─▶ + #20  (inlet 1: Summand (kalt))
    │   └─▶ random #43  (inlet 0: Bang (heiß))
    │       └─▶ * 0.01 #57  (inlet 0: Wert (heiß))
    │           └─▶ - #40  (inlet 0: Wert (heiß))
    │               └─▶ + #39  (inlet 0: Wert (heiß))
    │                   └─▶ clip -20000 20000  (inlet 0: Wert)
    │                       └─▶ floatatom #44  (inlet 0: Wert)
    └─▶ floatatom #61  (inlet 0: Wert)
        └─▶ t b f b  (inlet 0: Wert)
            ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
            │   ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
            │   ├─▶ floatatom #34  (inlet 0: Wert)
            │   │   └─▶ + #13  (inlet 1: Summand (kalt))
            │   │       ├─▶ outlet #14  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

