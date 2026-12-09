# simple-cycle-audio

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-audio.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-audio.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/simple-cycle-audio.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 5 |
| Verbindungen | 5 |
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
        └─▶ synth~, f 7  (inlet 0: Frequenz)
            ├─▶ out~ 0.1  (inlet 0: Audiosignal)
            └─▶ out~ 0.1  (inlet 1: Volume)
```

**Beteiligte Klassen**

- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `synth~` — monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide) · Inlets: 0: Frequenz · 1: Trigger · 2: Velocity
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1`
- `cycle 60 100 4`
- `tempo 120 0.25`
- `synth~, f 7`
- `out~ 0.1`

