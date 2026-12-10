# polysynth~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~.pd.txt#L1>

_47 Objekte · 60 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „clear“
└─▶ poly 8 1  (inlet 0: Note)
    ├─▶ floatatom #0  (inlet 0: Wert)
    │   └─▶ - 1  (inlet 0: Wert (heiß))
    │       └─▶ spigot 0  (inlet 0: Nachricht)
    │           └─▶ pack f f f 500 10 500  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │               ├─▶ listbox  (inlet 0: Liste)
    │               └─▶ clone synth-wrapper 8  (inlet 0: je nach Inhalt)
    │                   ├─▶ /~ 4 #13  (inlet 0: Signal)
    │                   │   └─▶ outlet~ #19  (inlet 0: Audiosignal)
    │                   └─▶ /~ 4 #20  (inlet 0: Signal)
    │                       └─▶ outlet~ #21  (inlet 0: Audiosignal)
    ├─▶ floatatom #1  (inlet 0: Wert)
    │   └─▶ stripnote  (inlet 0: Note)
    │       ├─▶ pack f f f 500 10 500  (inlet 1: Wert 2 (kalt))
    │       └─▶ pack f f f 500 10 500  (inlet 2: Wert 3 (kalt))
    └─▶ floatatom #2  (inlet 0: Wert)
        ├─▶ stripnote  (inlet 1: Velocity)
        └─▶ spigot 0  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))

msg „stop“
└─▶ poly 8 1  (inlet 0: Note)

inlet pitch
├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
├─▶ unpack 0 0 0 0 0 0 0 0  (inlet 0: Liste)
│   ├─▶ clip 0 127  (inlet 0: Wert)
│   │   └─▶ sel 0 #42  (inlet 0: Wert)
│   │       └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
│   │           └─▶ poly 8 1  (inlet 0: Note)
└─▶ floatatom #46  (inlet 0: Wert)

inlet vel
└─▶ pack  (inlet 1: Wert 2 (kalt))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

