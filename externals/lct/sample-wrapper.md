# sample-wrapper

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample-wrapper.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample-wrapper.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample-wrapper.pd.txt#L1>

_96 Objekte · 118 Verbindungen · Tiefe 2 · 3 Canvas-Ebene(n)_

## Beschreibung

Voice Numb at end

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

hsl
└─▶ t b f #8  (inlet 0: Wert)
    ├─▶ floatatom #1  (inlet 0: Wert)
    │   ├─▶ / 1  (inlet 0: Wert (heiß))
    │   │   └─▶ pack 0 f f  (inlet 2: Wert 3 (kalt))
    │   │       └─▶ msg „\$1 , \$2 \$3“  (inlet 0: Bang löst Ausgabe aus)
    │   │           └─▶ vline~ #0  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │   │               ├─▶ tabread4~ #20  (inlet 0: Index (Signal))
    │   │               │   └─▶ *~ 0.8 #18  (inlet 0: Signal)
    │   │               └─▶ tabread4~ #61  (inlet 0: Index (Signal))
    │   │                   └─▶ *~ 0.8 #60  (inlet 0: Signal)
    │   └─▶ floatatom #77  (inlet 0: Wert)
    │       └─▶ delay 0  (inlet 1: Verzögerung in ms (kalt))
    │           └─▶ bng #71  (inlet 0: beliebige Nachricht → Bang)
    │               └─▶ f #75  (inlet 0: setzen und ausgeben (heiß))
    │                   └─▶ outlet  (inlet 0: Wert)
    └─▶ floatatom [0.5–2]  (inlet 0: Wert)
        └─▶ / 1  (inlet 1: Divisor (kalt))

loadbang #22
└─▶ msg „60“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ f #23  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ floatatom #15  (inlet 0: Wert)
            └─▶ t b b f  (inlet 0: Wert)
                ├─▶ delay 3  (inlet 0: Bang)
                │   └─▶ f #2  (inlet 0: setzen und ausgeben (heiß))
                │       └─▶ pack 0 f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                ├─▶ delay 0  (inlet 0: Bang)
                ├─▶ msg „0 3 , 1 0 3“  (inlet 0: Bang löst Ausgabe aus)
                │   └─▶ vline~ #26  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
                │       ├─▶ *~ #27  (inlet 1: Faktor)
                │       │   └─▶ *~ #49  (inlet 0: Signal)
                │       └─▶ *~ #62  (inlet 1: Faktor)
                │           └─▶ *~ #63  (inlet 0: Signal)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

