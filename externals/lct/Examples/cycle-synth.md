# cycle-synth

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-synth.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-synth.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-synth.pd.txt#L1>

_18 Objekte · 20 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Click messgae boxes

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 100 4  (inlet 0: Pitch)
        ├─▶ midi 100 300 1  (inlet 0: je nach Konfiguration)
        ├─▶ synth~ 1000  (inlet 0: Frequenz)
        │   ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │   └─▶ out~ 0.1  (inlet 1: Volume)
        ├─▶ rand 100 20  (inlet 0: Bang)
        │   └─▶ floatatom #6  (inlet 0: Wert)
        │       ├─▶ midi 100 300 1  (inlet 1)
        │       └─▶ synth~ 1000  (inlet 1: Trigger)
        └─▶ periodic 32 80 20  (inlet 0: Bereich)
            └─▶ floatatom #7  (inlet 0: Wert)
                └─▶ mtof  (inlet 0: MIDI-Note)
                    └─▶ synth~ 1000  (inlet 2: Velocity)

hsl
└─▶ out~ 0.1  (inlet 2)

msg „48 52 55“
└─▶ cycle 60 100 4  (inlet 1: Velocity)

msg „2 1 1 1 1“
└─▶ cycle 60 100 4  (inlet 3)

floatatom „BPM“ [0–300]
└─▶ tempo 120 0.25  (inlet 1: BPM (kalt))

msg „64 66 71 73 74 66 64 73 71 66 74 73“
└─▶ cycle 60 100 4  (inlet 1: Velocity)

msg „1“
└─▶ cycle 60 100 4  (inlet 3)
```

