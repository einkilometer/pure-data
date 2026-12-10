# sampvoice2

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice2.pd.txt#L1>

_52 Objekte · 59 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

pitch in halftones
amplitude (dB)
sample number
start location (msec)
rise time (msec)
decay time (msec)
ARGUMENTS FOR NOTE ON:
note-on
note-off
This is an abstraction used by the polyphonic sampler , version 2 , which takes separate note-on and note-off messages. Unlike [sampvoice] (the first version) , there is no "duration" field , and the amplitude and pitch fields are reversed to make it easy to separate note-on from note-off messages (which have amplitude zero.), f 71
(Zero amplitude means note off other parameters are ignored.), f 31

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ route 0  (inlet 0: Liste)
    ├─▶ b  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ f #12  (inlet 0: setzen und ausgeben (heiß))
    │       └─▶ msg „0 \$1“  (inlet 0: Bang löst Ausgabe aus)
    │           └─▶ unpack f f  (inlet 0: Liste)
    │               ├─▶ dbtorms  (inlet 0: dB)
    │               │   └─▶ sqrt #5  (inlet 0: Wert (heiß))
    │               │       └─▶ sqrt #6  (inlet 0: Wert (heiß))
    │               └─▶ line~  (inlet 1: Dauer in ms)
    │                   ├─▶ *~ #9  (inlet 0: Signal)
    │                   │   ├─▶ *~ #10  (inlet 0: Signal)
    │                   │   └─▶ *~ #10  (inlet 1: Faktor)
    │                   └─▶ *~ #9  (inlet 1: Faktor)
    └─▶ unpack f f f f f f  (inlet 0: Liste)
        ├─▶ f #16  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ pack f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │       ├─▶ msg „1 5“  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ vline~ #41  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │       │       └─▶ *~ #0  (inlet 1: Faktor)
        │       │           └─▶ *~ #8  (inlet 0: Signal)
        │       ├─▶ msg „0 , \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ unpack f f  (inlet 0: Liste)
        │       ├─▶ msg „\$3 , \$4 1e+07“  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ vline~ #40  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │       │       └─▶ tabread4~  (inlet 0: Index (Signal))
        │       │           └─▶ *~ #0  (inlet 0: Signal)
        │       └─▶ msg „\$5“  (inlet 0: Bang löst Ausgabe aus)
        │           └─▶ makefilename sample%d  (inlet 0: Zahl)
        │               └─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
        │                   └─▶ tabread4~  (inlet 0: Index (Signal))
        ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        │   ├─▶ delay 5  (inlet 0: Bang)
        │   │   └─▶ t b b b  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

