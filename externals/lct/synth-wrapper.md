# synth-wrapper

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth-wrapper.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth-wrapper.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth-wrapper.pd.txt#L1>

_10 Objekte · 13 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ unpack f f f f f  (inlet 0: Liste)
    ├─▶ synth~ 500 10 500  (inlet 0: Frequenz)
    │   └─▶ panner~  (inlet 0: Signal)
    │       ├─▶ outlet~ #1  (inlet 0: Audiosignal)
    │       └─▶ outlet~ #5  (inlet 0: Audiosignal)
    ├─▶ synth~ 500 10 500  (inlet 1: Trigger)
    ├─▶ synth~ 500 10 500  (inlet 2: Velocity)
    ├─▶ synth~ 500 10 500  (inlet 3)
    └─▶ synth~ 500 10 500  (inlet 4)

msg „loadbang“
└─▶ random 8  (inlet 0: Bang (heiß))
    └─▶ + 1  (inlet 0: Wert (heiß))
        └─▶ / 10  (inlet 0: Wert (heiß))
            └─▶ panner~  (inlet 1: Position 0..1)
```

