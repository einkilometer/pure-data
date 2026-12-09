# drums~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/drums~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 12 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

bng „Hats“
└─▶ drums~, f 9  (inlet 2)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Kick_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 3)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Snare_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 4)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Hats_vol_(0-127)“ [0–127]
└─▶ drums~, f 9  (inlet 5)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `drums~` — synthetisches Schlagzeug · Inlets: 0: Trigger · 1: Level
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume

## Objekte

- `bng 15 250 50 0 empty empty Kick 17 7 0 10 #fcfcfc #000000`
- `bng 15 250 50 0 empty empty Snare 17 7 0 10 #fcfcfc #000000`
- `bng 15 250 50 0 empty empty Hats 17 7 0 10 #fcfcfc #000000`
- `5 0 127 1 Kick_vol_(0-127) - - 0`
- `5 0 127 1 Snare_vol_(0-127) - - 0`
- `5 0 127 1 Hats_vol_(0-127) - - 0`
- `out~ 0.1`
- `drums~, f 9`

