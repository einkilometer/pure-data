# filter-graph1

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph1.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph1.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph1.pd.txt#L1>

_37 Objekte · 41 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

arg 1: number of steps - arg2: frequency range
fudge to estimate settling time
[filter-graph1] -- generate sinusoids to test a filter
This , together with its companion [filter-graph2] , measures a filter's frequency and phase response. Here we count from 0 to n-1 (where n is the table size) and output the index and a complex sinusoid at each frequency to test., f 50

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ t b b  (inlet 0: Wert)
    ├─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ metro  (inlet 0: Start/Stopp (ungleich 0 startet))
    │       ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │       │   ├─▶ + 1  (inlet 0: Wert (heiß))
    │       │   │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │       │   ├─▶ t f f  (inlet 0: Wert)
    │       │   │   ├─▶ pack f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       │   │   │   └─▶ outlet  (inlet 0: Wert)
    │       │   │   ├─▶ *  (inlet 0: Wert (heiß))
    │       │   │   │   ├─▶ floatatom #7  (inlet 0: Wert)
    │       │   │   │   │   └─▶ phasor~  (inlet 0: Frequenz)
    │       │   │   │   └─▶ pack f f  (inlet 1: Wert 2 (kalt))
    │       │   │   └─▶ expr max(50 , 40000/($f2*max($f1 , 1)))  (inlet 0: variabler Eingang 1)
    │       │   │       ├─▶ floatatom #31  (inlet 0: Wert)
    │       │   │       │   └─▶ metro  (inlet 1: Intervall in ms (kalt))
    │       │   │       └─▶ pack f f  (inlet 1: Wert 2 (kalt))
    │       │   └─▶ >= \$1  (inlet 0: Wert (heiß))
    │       │       └─▶ sel 1  (inlet 0: Wert)
    │       │           └─▶ msg „0“ #5  (inlet 0: Bang löst Ausgabe aus)
    │       │               └─▶ metro  (inlet 0: Start/Stopp (ungleich 0 startet))
    │       └─▶ msg „0“ #19  (inlet 0: Bang löst Ausgabe aus)
    │           └─▶ phasor~  (inlet 1)
    │               ├─▶ -~ 0.25  (inlet 0: Signal)
    │               │   └─▶ cos~ #10  (inlet 0: Phasenindex)
    │               │       └─▶ outlet~ #14  (inlet 0: Audiosignal)
    │               └─▶ cos~ #9  (inlet 0: Phasenindex)
    │                   └─▶ outlet~ #13  (inlet 0: Audiosignal)
    ├─▶ msg „0“ #3  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ msg „; pd dsp 1“  (inlet 0: Bang löst Ausgabe aus)

loadbang
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

