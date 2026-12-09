# simple-cycle-midi

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-midi.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-midi.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-midi.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 4 |
| Verbindungen | 3 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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

**Beteiligte Klassen**

- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `midi` — MIDI-Eingang des Toolkits (Pitch/Velocity) · Inlets: 0: je nach Konfiguration
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1`
- `cycle 60 100 4`
- `midi, f 6`
- `tempo 120 0.25`

