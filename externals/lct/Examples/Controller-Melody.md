# Controller-Melody

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/Controller-Melody.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/Controller-Melody.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/Controller-Melody.pd.txt#L1>

_15 Objekte · 17 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

midi 8
└─▶ clip 21 93  (inlet 0: Wert)
    └─▶ hsl  (inlet 0: Wert)
        ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ floatatom  (inlet 0: Wert)
        │       └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
        │           └─▶ change  (inlet 0: Wert)
        │               └─▶ polysynth~, f 12  (inlet 0: Pitch (Inlet 1))
        │                   ├─▶ echo~ 250  (inlet 0: Signal)
        │                   └─▶ echo~ 250  (inlet 1: Verzögerung)
        └─▶ periodic 12 100 20  (inlet 0: Bereich)
            └─▶ polysynth~, f 12  (inlet 1: Velocity)

floatatom „Release“
└─▶ polysynth~, f 12  (inlet 4)

tgl „Start“
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ f  (inlet 0: setzen und ausgeben (heiß))

floatatom „Vol“ [0–1]
└─▶ out~ 0.1  (inlet 2)
```

