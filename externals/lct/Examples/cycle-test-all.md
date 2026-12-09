# cycle-test-all

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-test-all.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-test-all.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-test-all.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 16 |
| Verbindungen | 18 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Click message boxes

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    ├─▶ cycle 60 100 1  (inlet 0: Pitch)
    │   ├─▶ synth~ 1500  (inlet 0: Frequenz)
    │   │   ├─▶ out~ 0.1 #13  (inlet 0: Audiosignal)
    │   │   └─▶ out~ 0.1 #13  (inlet 1: Volume)
    │   └─▶ synth~ 1500  (inlet 1: Trigger)
    │       ├─▶ out~ 0.1 #13  (inlet 0: Audiosignal)  … bereits oben
    │       └─▶ out~ 0.1 #13  (inlet 1: Volume)  … bereits oben
    └─▶ cycle 36 100 4  (inlet 0: Pitch)
        ├─▶ synth~ 500  (inlet 0: Frequenz)
        │   ├─▶ out~ 0.1 #14  (inlet 0: Audiosignal)
        │   └─▶ out~ 0.1 #14  (inlet 1: Volume)
        └─▶ synth~ 500  (inlet 1: Trigger)
            ├─▶ out~ 0.1 #14  (inlet 0: Audiosignal)  … bereits oben
            └─▶ out~ 0.1 #14  (inlet 1: Volume)  … bereits oben

msg „100 80“
└─▶ cycle 60 100 1  (inlet 2)
    ├─▶ synth~ 1500  (inlet 0: Frequenz)  … bereits oben
    └─▶ synth~ 1500  (inlet 1: Trigger)  … bereits oben

floatatom „Delay_offset_in_ms“ [0–1000]
└─▶ cycle 60 100 1  (inlet 4)
    ├─▶ synth~ 1500  (inlet 0: Frequenz)  … bereits oben
    └─▶ synth~ 1500  (inlet 1: Trigger)  … bereits oben

msg „2 1 1 2 3 1“
└─▶ cycle 60 100 1  (inlet 3)
    ├─▶ synth~ 1500  (inlet 0: Frequenz)  … bereits oben
    └─▶ synth~ 1500  (inlet 1: Trigger)  … bereits oben

floatatom „BPM“ [0–300]
└─▶ tempo 120 0.25  (inlet 1: BPM (kalt))
    ├─▶ cycle 60 100 1  (inlet 0: Pitch)  … bereits oben
    └─▶ cycle 36 100 4  (inlet 0: Pitch)  … bereits oben

msg „60 64 67 0“
└─▶ cycle 60 100 1  (inlet 1: Velocity)
    ├─▶ synth~ 1500  (inlet 0: Frequenz)  … bereits oben
    └─▶ synth~ 1500  (inlet 1: Trigger)  … bereits oben

floatatom „Vol“ [0–1] #8
└─▶ out~ 0.1 #13  (inlet 2)

floatatom „Vol“ [0–1] #9
└─▶ out~ 0.1 #14  (inlet 2)
```

**Beteiligte Klassen**

- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `synth~` — monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide) · Inlets: 0: Frequenz · 1: Trigger · 2: Velocity
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1`
- `cycle 60 100 1`
- `100 80`
- `5 0 1000 1 Delay_offset_in_ms - - 0`
- `2 1 1 2 3 1`
- `5 0 300 1 BPM - - 0`
- `60 64 67 0`
- `tempo 120 0.25`
- `5 0 1 1 Vol\ 1 - - 0`
- `5 0 1 1 Vol\ 2 - - 0`
- `cycle 36 100 4`
- `synth~ 1500`
- `out~ 0.1` ×2
- `synth~ 500`

