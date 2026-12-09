# cycle-synth

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-synth.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-synth.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-synth.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 18 |
| Verbindungen | 20 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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
        │           ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
        │           └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
        └─▶ periodic 32 80 20  (inlet 0: Bereich)
            └─▶ floatatom #7  (inlet 0: Wert)
                └─▶ mtof  (inlet 0: MIDI-Note)
                    └─▶ synth~ 1000  (inlet 2: Velocity)
                        ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
                        └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

hsl
└─▶ out~ 0.1  (inlet 2)

msg „48 52 55“
└─▶ cycle 60 100 4  (inlet 1: Velocity)
    ├─▶ midi 100 300 1  (inlet 0: je nach Konfiguration)  … bereits oben
    ├─▶ synth~ 1000  (inlet 0: Frequenz)  … bereits oben
    ├─▶ rand 100 20  (inlet 0: Bang)  … bereits oben
    └─▶ periodic 32 80 20  (inlet 0: Bereich)  … bereits oben

msg „2 1 1 1 1“
└─▶ cycle 60 100 4  (inlet 3)
    ├─▶ midi 100 300 1  (inlet 0: je nach Konfiguration)  … bereits oben
    ├─▶ synth~ 1000  (inlet 0: Frequenz)  … bereits oben
    ├─▶ rand 100 20  (inlet 0: Bang)  … bereits oben
    └─▶ periodic 32 80 20  (inlet 0: Bereich)  … bereits oben

floatatom „BPM“ [0–300]
└─▶ tempo 120 0.25  (inlet 1: BPM (kalt))
    └─▶ cycle 60 100 4  (inlet 0: Pitch)  … bereits oben

msg „64 66 71 73 74 66 64 73 71 66 74 73“
└─▶ cycle 60 100 4  (inlet 1: Velocity)
    ├─▶ midi 100 300 1  (inlet 0: je nach Konfiguration)  … bereits oben
    ├─▶ synth~ 1000  (inlet 0: Frequenz)  … bereits oben
    ├─▶ rand 100 20  (inlet 0: Bang)  … bereits oben
    └─▶ periodic 32 80 20  (inlet 0: Bereich)  … bereits oben

msg „1“
└─▶ cycle 60 100 4  (inlet 3)
    ├─▶ midi 100 300 1  (inlet 0: je nach Konfiguration)  … bereits oben
    ├─▶ synth~ 1000  (inlet 0: Frequenz)  … bereits oben
    ├─▶ rand 100 20  (inlet 0: Bang)  … bereits oben
    └─▶ periodic 32 80 20  (inlet 0: Bereich)  … bereits oben
```

**Beteiligte Klassen**

- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hsl` — Horizontaler Schieberegler (UI) · Inlets: 0: Wert
- `midi` — MIDI-Eingang des Toolkits (Pitch/Velocity) · Inlets: 0: je nach Konfiguration
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `mtof` — MIDI-Note → Frequenz in Hz · Inlets: 0: MIDI-Note
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `periodic` — periodische Wellenform um eine Mitte · Inlets: 0: Bereich · 1: Mitte
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich
- `synth~` — monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide) · Inlets: 0: Frequenz · 1: Trigger · 2: Velocity
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `cycle 60 100 4`
- `hsl 50 15 0 1 0 0 empty empty Volume -2 -8 0 10 #fcfcfc`
- `48 52 55`
- `2 1 1 1 1`
- `rand 100 20`
- `5 0 0 0 - - - 0` ×2
- `mtof`
- `periodic 32 80 20`
- `5 0 300 1 BPM - - 0`
- `64 66 71 73 74 66 64 73 71 66 74 73`
- `1`
- `midi 100 300 1`
- `tempo 120 0.25`
- `synth~ 1000`
- `out~ 0.1`

