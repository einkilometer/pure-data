# synth~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~-help.pd.txt#L1>

_11 Objekte · 8 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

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

floatatom „Filter_cutoff_(Hz)“ [0–10000]
└─▶ synth~ 500  (inlet 2: Velocity)

floatatom „Attack_(ms)“ [0–1000]
└─▶ synth~ 500  (inlet 3)

floatatom „Release_(ms)“ [0–2000]
└─▶ synth~ 500  (inlet 4)

floatatom „Glide“ [0–10000]
└─▶ synth~ 500  (inlet 5)
```

