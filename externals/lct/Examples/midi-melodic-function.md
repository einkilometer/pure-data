# midi-melodic-function

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-melodic-function.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-melodic-function.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-melodic-function.pd.txt#L1>

_8 Objekte · 7 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 114 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 0 100 1  (inlet 0: Pitch)
        ├─▶ midi, f 6  (inlet 1)
        └─▶ periodic 32 60 12  (inlet 0: Bereich)
            └─▶ periodic 16 60 4  (inlet 0: Bereich)
                └─▶ quant 0 2 4 5 7 9 11  (inlet 0: Pitch)
                    └─▶ midi, f 6  (inlet 0: je nach Konfiguration)
```

