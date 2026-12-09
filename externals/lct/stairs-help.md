# stairs-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/stairs-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

or

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom „start_val“
└─▶ ramp 16 0 10  (inlet 2)
    └─▶ floatatom  (inlet 0: Wert)

floatatom „end_val“
└─▶ ramp 16 0 10  (inlet 3)
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben

floatatom „Step“
└─▶ ramp 16 0 10  (inlet 0: Zielwert)
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben

bng „Reset“
└─▶ ramp 16 0 10  (inlet 5)
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben

floatatom „Number_of_Steps“ [0–100]
└─▶ ramp 16 0 10  (inlet 1: Dauer in ms)
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben

bng „Inc“
└─▶ ramp 16 0 10  (inlet 0: Zielwert)
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben

floatatom „power“
└─▶ ramp 16 0 10  (inlet 4)
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `ramp` — Rampenregler: fährt in einer Dauer auf einen neuen Wert · Inlets: 0: Zielwert · 1: Dauer in ms

## Objekte

- `5 0 0 2 start_val - - 0`
- `5 0 0 2 end_val - - 0`
- `5 0 0 2 Step - - 0`
- `bng 15 250 50 0 empty empty Reset 0 -10 0 12 #fcfcfc`
- `ramp 16 0 10`
- `5 0 0 0 - - - 0`
- `5 0 100 2 Number_of_Steps - - 0`
- `bng 15 250 50 0 empty empty Inc 0 -10 0 12 #fcfcfc #000000`
- `5 0 0 2 power - - 0`

