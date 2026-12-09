# fm~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

args = mod depth , mod index , attack , release
Simple 2-operator Frequency Modulation synthesizer

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom „MIDI_Pitch_(0-127)“ [0–127]
└─▶ fm~ 20 1, f 11  (inlet 0: Frequenz)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

floatatom „MIDI_Velocity_(0-127)“ [0–127]
└─▶ fm~ 20 1, f 11  (inlet 1: Trigger)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Modulation_Index_(0-100+)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 2: Modulationstiefe)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Attack_(ms)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 4)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Release_(ms)“ [0–2000]
└─▶ fm~ 20 1, f 11  (inlet 5)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Modulator_Frequency_Ratio_(0-20+)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 3: Modulationsindex)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Glide_(ms)“ [0–2000]
└─▶ fm~ 20 1, f 11  (inlet 6)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
```

**Beteiligte Klassen**

- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `fm~` — 2-Operator-FM-Synth · Inlets: 0: Frequenz · 1: Trigger · 2: Modulationstiefe · 3: Modulationsindex
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume

## Objekte

- `5 0 127 2 MIDI_Pitch_(0-127) - - 0`
- `5 0 127 2 MIDI_Velocity_(0-127) - - 0`
- `5 0 1000 2 Modulation_Index_(0-100+) - - 0`
- `5 0 1000 2 Attack_(ms) - - 0`
- `5 0 2000 2 Release_(ms) - - 0`
- `5 0 1000 2 Modulator_Frequency_Ratio_(0-20+) -`
- `out~ 0.1`
- `fm~ 20 1, f 11`
- `5 0 2000 2 Glide_(ms) - - 0`

