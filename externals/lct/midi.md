# midi

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi.pd.txt#L1>

_98 Objekte · 105 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

pitch
velocity
Duration
Channel
MIDI Output
CC number
Pitch
Velocity
CC Val
Cc Val scaled
note off

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #0
└─▶ route float reset list  (inlet 0: Liste)
    ├─▶ int #32  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ floatatom #21  (inlet 0: Wert)
    │       └─▶ t f f  (inlet 0: Wert)
    │           ├─▶ spigot 1 #18  (inlet 0: Nachricht)
    │           │   ├─▶ t b f #27  (inlet 0: Wert)
    │           │   │   ├─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │           │   │   │   └─▶ array set \$0-pitchState  (inlet 0)
    │           │   │   ├─▶ array set \$0-pitchState  (inlet 1)
    │           │   │   └─▶ pipe 200  (inlet 0: Wert (heiß))
    │           │   │       └─▶ t b f #28  (inlet 0: Wert)
    │           │   └─▶ makenote 100 200  (inlet 0: Note (heiß))
    │           │       ├─▶ noteout 1  (inlet 0: Note)
    │           │       └─▶ noteout 1  (inlet 1: Velocity)
    │           └─▶ array get \$0-pitchState 1  (inlet 0)
    │               └─▶ floatatom #22  (inlet 0: Wert)
    │                   └─▶ != 1  (inlet 0: Wert (heiß))
    │                       └─▶ floatatom #20  (inlet 0: Wert)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ Unterpatch #58  (inlet 0: je nach Inhalt)
    └─▶ Unterpatch #60  (inlet 0: je nach Inhalt)
        └─▶ int #32  (inlet 0: setzen und ausgeben (heiß))

inlet #1
└─▶ t f b f  (inlet 0: Wert)
    ├─▶ -  (inlet 0: Wert (heiß))
    │   └─▶ int #38  (inlet 0: setzen und ausgeben (heiß))
    │       └─▶ clip 0 127  (inlet 0: Wert)
    │           └─▶ makenote 100 200  (inlet 1: Velocity)
    ├─▶ random  (inlet 0: Bang (heiß))
    │   ├─▶ floatatom #35  (inlet 0: Wert)
    │   └─▶ / 10  (inlet 0: Wert (heiß))
    │       └─▶ -  (inlet 1: Subtrahend (kalt))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

