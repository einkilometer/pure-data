# randchord-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord-help.pd.txt#L1>

_19 Objekte · 18 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Generate a chord with random pitches
args - noteNumb centralPitch pitchDeviation pitchSet
Scale (pitchSet)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 141.6 0.25  (inlet 0: Start/Stopp)
    ├─▶ cycle, f 10  (inlet 0: Pitch)
    │   └─▶ bng „Send“  (inlet 0: beliebige Nachricht → Bang)
    │       └─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 5)
    │           └─▶ polysynth~  (inlet 0: Pitch (Inlet 1))
    │               ├─▶ out~ 0.5  (inlet 0: Audiosignal)
    │               └─▶ out~ 0.5  (inlet 1: Volume)
    └─▶ % 16  (inlet 0: Wert (heiß))
        └─▶ sel 0  (inlet 0: Wert)
            └─▶ bng „Gen“  (inlet 0: beliebige Nachricht → Bang)
                └─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 0: Bang)

loadbang
├─▶ msg „1 1 2 4 2 2 4“  (inlet 0: Bang löst Ausgabe aus)
│   └─▶ cycle, f 10  (inlet 3)
└─▶ msg „0 2 4 7 9“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 4)

floatatom „Note“
└─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 1)

floatatom „Central“ [12–110]
└─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 2)

floatatom „Pitch“ [12–127]
└─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 3)
```

