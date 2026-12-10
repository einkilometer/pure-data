# midi-random-chords

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-random-chords.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-random-chords.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-random-chords.pd.txt#L1>

_11 Objekte · 15 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 114 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 80 12  (inlet 0: Pitch)
        ├─▶ rand 60 10  (inlet 0: Bang)
        │   ├─▶ rand 60 4  (inlet 0: Bang)
        │   │   └─▶ quant 0 2 3 5 7 8 10  (inlet 0: Pitch)
        │   │       ├─▶ midi, f 6  (inlet 0: je nach Konfiguration)
        │   │       └─▶ rand 100 20  (inlet 0: Bang)
        │   │           └─▶ midi, f 6  (inlet 1)
        │   ├─▶ rand 60 12  (inlet 0: Bang)
        │   │   └─▶ quant 0 2 3 5 7 8 10  (inlet 0: Pitch)
        │   └─▶ quant 0 2 3 5 7 8 10  (inlet 0: Pitch)
        ├─▶ * 80  (inlet 0: Wert (heiß))
        │   └─▶ midi, f 6  (inlet 2)
        └─▶ rand 80 30  (inlet 0: Bang)
            └─▶ * 80  (inlet 1: Faktor (kalt))
```

