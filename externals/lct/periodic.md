# periodic

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic.pd.txt#L1>

_29 Objekte · 29 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Integer
Integer
Float
Float

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet step
└─▶ route float bang  (inlet 0: Liste)
    ├─▶ mod  (inlet 0: Wert (heiß))
    │   └─▶ expr cos($f1 * 6.2918 / $f2)  (inlet 0: variabler Eingang 1)
    │       └─▶ floatatom #7  (inlet 0: Wert)
    │           └─▶ * 1  (inlet 0: Wert (heiß))
    │               └─▶ + 0  (inlet 0: Wert (heiß))
    │                   ├─▶ outlet #6  (inlet 0: Wert)
    │                   └─▶ msg „\$1 200“  (inlet 0: Bang löst Ausgabe aus)
    │                       └─▶ line 0 1  (inlet 0: Zielwert)
    └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        ├─▶ + 1  (inlet 0: Wert (heiß))
        │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ mod  (inlet 0: Wert (heiß))

inlet steps
├─▶ floatatom #4  (inlet 0: Wert)
│   ├─▶ mod  (inlet 1: Teiler (kalt))
│   └─▶ expr cos($f1 * 6.2918 / $f2)  (inlet 1: variabler Eingang 2)
└─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

inlet centre
└─▶ + 0  (inlet 1: Summand (kalt))

inlet range
└─▶ * 1  (inlet 1: Faktor (kalt))

loadbang #9
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr if($f1 == 0 , 16 , $f1)  (inlet 0: variabler Eingang 1)
        └─▶ floatatom #4  (inlet 0: Wert)

loadbang #13
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

