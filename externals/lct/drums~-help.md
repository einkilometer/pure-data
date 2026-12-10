# drums~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pd.txt#L1>

_12 Objekte · 8 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Simple synthesized drum kit
Args: kick level ,
snare level ,
hats level

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng „Kick“
└─▶ drums~, f 9  (inlet 0: Trigger)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

bng „Snare“
└─▶ drums~, f 9  (inlet 1: Level)

bng „Hats“
└─▶ drums~, f 9  (inlet 2)

floatatom „Kick_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 3)

floatatom „Snare_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 4)

floatatom „Hats_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 5)
```

