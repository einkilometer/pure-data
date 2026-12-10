# midi-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pd.txt#L1>

_17 Objekte · 9 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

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

floatatom „BPM“ [0–300]
└─▶ tempo 90 0.25  (inlet 1: BPM (kalt))

msg „loadbang“
└─▶ msg „64 66 71 73 74 66 64 73 71 66 74 73“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ cycle 60 100 1  (inlet 1: Velocity)

msg „reset“
└─▶ midi 100 240 1 21  (inlet 0: je nach Konfiguration)
```

