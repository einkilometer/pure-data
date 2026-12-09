# synth-wrapper

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth-wrapper.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth-wrapper.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth-wrapper.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 13 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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
    │   └─▶ panner~  (inlet 0: Signal)  … bereits oben
    ├─▶ synth~ 500 10 500  (inlet 2: Velocity)
    │   └─▶ panner~  (inlet 0: Signal)  … bereits oben
    ├─▶ synth~ 500 10 500  (inlet 3)
    │   └─▶ panner~  (inlet 0: Signal)  … bereits oben
    └─▶ synth~ 500 10 500  (inlet 4)
        └─▶ panner~  (inlet 0: Signal)  … bereits oben

msg „loadbang“
└─▶ random 8  (inlet 0: Bang (heiß))
    └─▶ + 1  (inlet 0: Wert (heiß))
        └─▶ / 10  (inlet 0: Wert (heiß))
            └─▶ panner~  (inlet 1: Position 0..1)
                ├─▶ outlet~ #1  (inlet 0: Audiosignal)  … bereits oben
                └─▶ outlet~ #5  (inlet 0: Audiosignal)  … bereits oben
```

**Beteiligte Klassen**

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `panner~` — verteilt ein Signal auf links/rechts · Inlets: 0: Signal · 1: Position 0..1
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `synth~` — monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide) · Inlets: 0: Frequenz · 1: Trigger · 2: Velocity
- `unpack` — vereinzelt eine Liste auf mehrere Outlets · Inlets: 0: Liste

## Objekte

- `inlet`
- `outlet~` ×2
- `unpack f f f f f`
- `/ 10`
- `loadbang`
- `panner~`
- `synth~ 500 10 500`
- `+ 1`
- `random 8`

