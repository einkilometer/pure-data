# defer-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pd.txt#L1>

_11 Objekte · 10 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Schedule an event into the future
by delaying it by a number of beats.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom „data“ [30–90]
├─▶ defer 120 4  (inlet 0: Wert (wird verzögert gesendet))
│   └─▶ floatatom  (inlet 0: Wert)
│       └─▶ mtof  (inlet 0: MIDI-Note)
│           └─▶ osc~  (inlet 0: Frequenz)
│               ├─▶ out~ 0.1  (inlet 0: Audiosignal)
│               └─▶ out~ 0.1  (inlet 1: Volume)
└─▶ mtof  (inlet 0: MIDI-Note)

floatatom „beats“
└─▶ defer 120 4  (inlet 2: Beats (kalt))

floatatom „BPM“
└─▶ defer 120 4  (inlet 1: Tempo in BPM (kalt))

floatatom „Vol“ [0–1]
└─▶ out~ 0.1  (inlet 2)
```

