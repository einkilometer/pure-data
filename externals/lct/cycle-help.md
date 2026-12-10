# cycle-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle-help.pd.txt#L1>

_25 Objekte · 13 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Pitch
Vel
Dur
Beat count
Pulse count
Velocity
Pitches
Dur
Send reset to align
all cycle objects

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl „Start“
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 100 4, f 16  (inlet 0: Pitch)
        ├─▶ floatatom #1  (inlet 0: Wert)
        ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ floatatom #6  (inlet 0: Wert)
        ├─▶ floatatom #4  (inlet 0: Wert)
        ├─▶ floatatom #13  (inlet 0: Wert)
        └─▶ floatatom #15  (inlet 0: Wert)

bng „Reset“
└─▶ cycle 60 100 4, f 16  (inlet 4)

msg „60 64“
└─▶ cycle 60 100 4, f 16  (inlet 1: Velocity)

msg „100 80 40“
└─▶ cycle 60 100 4, f 16  (inlet 2)

msg „8 2“
└─▶ cycle 60 100 4, f 16  (inlet 3)

bng #22
└─▶ s lct-cycle-reset  (inlet 0: Nachricht)
```

