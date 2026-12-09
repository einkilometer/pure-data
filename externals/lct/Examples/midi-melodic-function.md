# midi-melodic-function

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-melodic-function.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-melodic-function.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-melodic-function.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 8 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `midi` — MIDI-Eingang des Toolkits (Pitch/Velocity) · Inlets: 0: je nach Konfiguration
- `periodic` — periodische Wellenform um eine Mitte · Inlets: 0: Bereich · 1: Mitte
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #c4fcc4 #000000 #000000 0 1`
- `midi, f 6`
- `bng 15 250 50 0 empty empty Reset\ phase 17 7 0 10 #fce0c4 #000000 #000000`
- `quant 0 2 4 5 7 9 11`
- `periodic 16 60 4`
- `periodic 32 60 12`
- `tempo 114 0.25`
- `cycle 0 100 1`

