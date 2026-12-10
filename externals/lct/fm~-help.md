# fm~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~-help.pd.txt#L1>

_11 Objekte · 9 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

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

floatatom „Modulation_Index_(0-100+)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 2: Modulationstiefe)

floatatom „Attack_(ms)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 4)

floatatom „Release_(ms)“ [0–2000]
└─▶ fm~ 20 1, f 11  (inlet 5)

floatatom „Modulator_Frequency_Ratio_(0-20+)“ [0–1000]
└─▶ fm~ 20 1, f 11  (inlet 3: Modulationsindex)

floatatom „Glide_(ms)“ [0–2000]
└─▶ fm~ 20 1, f 11  (inlet 6)
```

