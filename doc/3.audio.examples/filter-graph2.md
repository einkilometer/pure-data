# filter-graph2

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph2.pd.txt#L1>

_59 Objekte · 57 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

test sinusoid:
cos
sin
output of filter
we're testing
index and time to next step
----- from filter-graph1's 3 outlets: -------
clear filters
to start
check if any table
is specified for phase
(don't compute it if
not.)
1: table name for frequency response
creation arguments:
2 (optional): table name for phase response
cutoff freq. for low-pass filters, f 16
[filter-graph2]: measures frequency and phase response of a filter , which should be driven by a [filter-graph1] object. We need the three outputs of filter-graph1 , plus the filter output., f 64

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ unpack  (inlet 0: Liste)
    ├─▶ sel 0  (inlet 0: Wert)
    │   ├─▶ - 1  (inlet 0: Wert (heiß))
    │   │   └─▶ t b f b  (inlet 0: Wert)
    │   │       ├─▶ t b b #2  (inlet 0: Wert)
    │   │       │   ├─▶ snapshot~ #4  (inlet 0: Signal)
    │   │       │   │   └─▶ t f f b  (inlet 0: Wert)
    │   │       │   │       ├─▶ expr sqrt($f1*$f1 + $f2*$f2)/$f3  (inlet 0: variabler Eingang 1)
    │   │       │   │       ├─▶ swap  (inlet 0: Wert A)
    │   │       │   │       └─▶ f #28  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ snapshot~ #5  (inlet 0: Signal)
    │   │       │       ├─▶ expr sqrt($f1*$f1 + $f2*$f2)/$f3  (inlet 1: variabler Eingang 2)
    │   │       │       │   └─▶ t f b #24  (inlet 0: Wert)
    │   │       │       └─▶ * -1  (inlet 0: Wert (heiß))
    │   │       │           └─▶ swap  (inlet 1: Wert B)
    │   │       ├─▶ f #17  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   │       │   └─▶ tabwrite \$1  (inlet 1: Wert)
    │   │       ├─▶ f #21  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   │       │   └─▶ tabwrite \$2  (inlet 1: Wert)
    │   │       └─▶ t b b #12  (inlet 0: Wert)
    │   │           ├─▶ symbol \$2  (inlet 0: Symbol)
    │   │           │   └─▶ sel symbol, f 11  (inlet 0: Wert)
    │   │           │       ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    │   │           │       └─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │   │           └─▶ symbol  (inlet 0: Symbol)
    │   │               └─▶ sel symbol, f 11  (inlet 1)
    │   └─▶ b  (inlet 0: beliebige Nachricht → Bang)
    │       ├─▶ butterworth3~ 80 100000 0 #6  (inlet 4)
    │       │   └─▶ snapshot~ #5  (inlet 0: Signal)
    │       └─▶ butterworth3~ 80 100000 0 #53  (inlet 4)
    │           └─▶ snapshot~ #4  (inlet 0: Signal)
    └─▶ expr 10000/$f1  (inlet 0: variabler Eingang 1)
        └─▶ floatatom #55  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

