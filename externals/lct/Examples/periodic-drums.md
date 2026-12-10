# periodic-drums

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/periodic-drums.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/periodic-drums.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/periodic-drums.pd.txt#L1>

_6 Objekte · 6 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.5  (inlet 0: Start/Stopp)
    └─▶ periodic 4 42 4  (inlet 0: Bereich)
        └─▶ floatatom  (inlet 0: Wert)
            └─▶ drums~, f 10  (inlet 0: Trigger)
                ├─▶ out~ 0.1  (inlet 0: Audiosignal)
                └─▶ out~ 0.1  (inlet 1: Volume)
```

