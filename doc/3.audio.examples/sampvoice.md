# sampvoice

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice.pd.txt#L1>

_49 Objekte · 59 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

This is an abstraction used by the polyphonic sampler., f 27
ARGUMENTS FOR NOTES:
pitch in halftones
amplitude (dB)
sample number
duration (msec)
start location (msec)
rise time (msec)
decay time (msec)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ unpack f f f f f f f  (inlet 0: Liste)
    ├─▶ f #17  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   └─▶ mtof  (inlet 0: MIDI-Note)
    │       └─▶ / 261.62  (inlet 0: Wert (heiß))
    │           └─▶ * 4.8e+08  (inlet 0: Wert (heiß))
    │               └─▶ +  (inlet 0: Wert (heiß))
    │                   └─▶ pack f f f f f  (inlet 3)
    │                       ├─▶ msg „1 5“  (inlet 0: Bang löst Ausgabe aus)
    │                       ├─▶ msg „0 , \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
    │                       ├─▶ msg „\$3 , \$4 1e+07“  (inlet 0: Bang löst Ausgabe aus)
    │                       └─▶ msg „\$5“  (inlet 0: Bang löst Ausgabe aus)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    │   ├─▶ delay 5  (inlet 0: Bang)
    │   │   └─▶ t b b b  (inlet 0: Wert)
    │   │       ├─▶ f #16  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ pack f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   │       ├─▶ f #17  (inlet 0: setzen und ausgeben (heiß))
    │   │       ├─▶ f #13  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ pack f f f f f  (inlet 1: Wert 2 (kalt))
    │   │       ├─▶ f #14  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ * 48  (inlet 0: Wert (heiß))
    │   │       │       └─▶ + 1  (inlet 0: Wert (heiß))
    │   │       │           ├─▶ +  (inlet 1: Summand (kalt))
    │   │       │           └─▶ pack f f f f f  (inlet 2: Wert 3 (kalt))
    │   │       ├─▶ f #15  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ pack f f f f f  (inlet 4)
    │   │       └─▶ del  (inlet 0: Wert)
    │   │           └─▶ f #12  (inlet 0: setzen und ausgeben (heiß))
    │   │               └─▶ msg „0 \$1“  (inlet 0: Bang löst Ausgabe aus)
    │   │                   └─▶ unpack  (inlet 0: Liste)
    │   └─▶ msg „0 5“  (inlet 0: Bang löst Ausgabe aus)
    │       └─▶ vline~ #40  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │           └─▶ *~ #0  (inlet 1: Faktor)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

