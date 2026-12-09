# synth~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Simple mono subtractive synthesizer
args = filter cutoff , attack , release , glide
outlets - audio out , amp env level

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom „MIDI_pitch“ [0–127]
└─▶ synth~ 500  (inlet 0: Frequenz)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

floatatom „MIDI_Velocity“ [0–127]
└─▶ synth~ 500  (inlet 1: Trigger)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Filter_cutoff_(Hz)“ [0–10000]
└─▶ synth~ 500  (inlet 2: Velocity)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Attack_(ms)“ [0–1000]
└─▶ synth~ 500  (inlet 3)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Release_(ms)“ [0–2000]
└─▶ synth~ 500  (inlet 4)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Glide“ [0–10000]
└─▶ synth~ 500  (inlet 5)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
```

**Beteiligte Klassen**

- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `synth~` — monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide) · Inlets: 0: Frequenz · 1: Trigger · 2: Velocity

## Objekte

- `5 0 127 2 MIDI_pitch - - 0`
- `5 0 127 2 MIDI_Velocity - - 0`
- `5 0 10000 2 Filter_cutoff_(Hz) - - 0`
- `5 0 1000 2 Attack_(ms) - - 0`
- `5 0 2000 2 Release_(ms) - - 0`
- `out~ 0.1`
- `synth~ 500`
- `5 0 10000 2 Glide\ (ms) - - 0`

