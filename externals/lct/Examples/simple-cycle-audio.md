# simple-cycle-audio

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-audio.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-audio.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-audio.pd.txt#L1>

_5 Objekte · 5 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 100 4  (inlet 0: Pitch)
        └─▶ synth~, f 7  (inlet 0: Frequenz)
            ├─▶ out~ 0.1  (inlet 0: Audiosignal)
            └─▶ out~ 0.1  (inlet 1: Volume)
```

