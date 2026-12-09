# midi-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 17 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

outlet = pitch , velocity , cc val , c val (0-1)
Inlet will prevent retriggering of sounding notes
Manages MIDI input and output in one place
Best to use for one or the other if adding args
CC Channel is ignored
args = velocity , duration , channel , CC numb
inlets = Pitch , Velocity , Duration , Channel ,
reset meaage - sends note-off to all pitches

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 90 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 100 1  (inlet 0: Pitch)
        ├─▶ midi 100 240 1 21  (inlet 0: je nach Konfiguration)
        │   └─▶ floatatom „CC“  (inlet 0: Wert)
        └─▶ midi 100 240 1 21  (inlet 1)
            └─▶ floatatom „CC“  (inlet 0: Wert)  … bereits oben

floatatom „BPM“ [0–300]
└─▶ tempo 90 0.25  (inlet 1: BPM (kalt))
    └─▶ cycle 60 100 1  (inlet 0: Pitch)  … bereits oben

msg „loadbang“
└─▶ msg „64 66 71 73 74 66 64 73 71 66 74 73“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ cycle 60 100 1  (inlet 1: Velocity)
        ├─▶ midi 100 240 1 21  (inlet 0: je nach Konfiguration)  … bereits oben
        └─▶ midi 100 240 1 21  (inlet 1)  … bereits oben

msg „reset“
└─▶ midi 100 240 1 21  (inlet 0: je nach Konfiguration)
    └─▶ floatatom „CC“  (inlet 0: Wert)  … bereits oben
```

**Beteiligte Klassen**

- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `midi` — MIDI-Eingang des Toolkits (Pitch/Velocity) · Inlets: 0: je nach Konfiguration
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `64 66 71 73 74 66 64 73 71 66 74 73`
- `cycle 60 100 1`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `5 0 300 1 BPM - - 0`
- `tempo 90 0.25`
- `5 0 0 1 CC\ out - - 0`
- `midi 100 240 1 21`
- `loadbang`
- `reset`

