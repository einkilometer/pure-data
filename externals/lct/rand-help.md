# rand-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/rand-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 24 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Null
Linear
Gaussian
Walk
Mean-Dev
Start-Dev-Min-Max
Centre-Dev
inlets - trig , centre , dev , min , max

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng #1
└─▶ rand  (inlet 0: Bang)
    ├─▶ floatatom #2  (inlet 0: Wert)
    └─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)

bng #4
└─▶ rand 5 5  (inlet 0: Bang)
    ├─▶ floatatom #5  (inlet 0: Wert)
    └─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)

bng #7
└─▶ rand 60 3  (inlet 0: Bang)
    ├─▶ floatatom #9  (inlet 0: Wert)
    └─▶ bng #8  (inlet 0: beliebige Nachricht → Bang)

bng #14
└─▶ rand 60 4 20 90  (inlet 0: Bang)
    ├─▶ floatatom #16  (inlet 0: Wert)
    └─▶ bng #15  (inlet 0: beliebige Nachricht → Bang)
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich

## Objekte

- `rand`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×5
- `5 0 0 0 - - - 0` ×4
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc` ×3
- `rand 60 4 20 90`
- `rand 60 3`
- `rand 5 5`

