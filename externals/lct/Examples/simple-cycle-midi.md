# simple-cycle-midi

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-midi.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-midi.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-midi.pd.txt#L1>

_4 Objekte · 3 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 100 4  (inlet 0: Pitch)
        └─▶ midi, f 6  (inlet 0: je nach Konfiguration)
```

