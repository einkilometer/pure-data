# fm-wrapper

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm-wrapper.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm-wrapper.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm-wrapper.pd.txt#L1>

_10 Objekte · 14 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ unpack f f f f f f  (inlet 0: Liste)
    ├─▶ fm~ 20 1 12 350  (inlet 0: Frequenz)
    │   └─▶ panner~  (inlet 0: Signal)
    │       ├─▶ outlet~ #1  (inlet 0: Audiosignal)
    │       └─▶ outlet~ #6  (inlet 0: Audiosignal)
    ├─▶ fm~ 20 1 12 350  (inlet 1: Trigger)
    ├─▶ fm~ 20 1 12 350  (inlet 2: Modulationstiefe)
    ├─▶ fm~ 20 1 12 350  (inlet 3: Modulationsindex)
    ├─▶ fm~ 20 1 12 350  (inlet 4)
    └─▶ fm~ 20 1 12 350  (inlet 5)

msg „loadbang“
└─▶ random 6  (inlet 0: Bang (heiß))
    └─▶ + 2  (inlet 0: Wert (heiß))
        └─▶ / 10  (inlet 0: Wert (heiß))
            └─▶ panner~  (inlet 1: Position 0..1)
```

