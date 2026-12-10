# map

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map.pd.txt#L1>

_23 Objekte · 22 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Y = (X-A)/(B-A) * (D-C) + C

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet input
└─▶ clip 0 127  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 0: variabler Eingang 1)
        └─▶ outlet  (inlet 0: Wert)

inlet in-min
└─▶ floatatom #8  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 1: variabler Eingang 2)

inlet in-max
└─▶ floatatom #12  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 2)

inlet out-min
└─▶ floatatom #15  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 3)

inlet out-max
└─▶ floatatom #18  (inlet 0: Wert)
    └─▶ expr ($f1-$f2)/($f3-$f2)*($f5-$f4)+$f4  (inlet 4)

loadbang
└─▶ s \$0-lb  (inlet 0: Nachricht)

r \$0-lb #11
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ floatatom #8  (inlet 0: Wert)
    └─▶ clip 0 127  (inlet 1: untere Grenze)

r \$0-lb #13
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ floatatom #12  (inlet 0: Wert)
    └─▶ clip 0 127  (inlet 2: obere Grenze)

r \$0-lb #16
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

