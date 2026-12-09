# modrand-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 12 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

When the input modulo is 0 then bang a random outlet
Argumnets: Mod value , Max rand value (1-4)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    └─▶ floatatom „Input“  (inlet 0: Wert)
        └─▶ modrand 4 4  (inlet 0: Zählerwert)
            ├─▶ bng #1  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)
            └─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)

floatatom „Modulo“ [0–100]
└─▶ modrand 4 4  (inlet 1)
    ├─▶ bng #1  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

floatatom „Number“
└─▶ modrand 4 4  (inlet 2)
    ├─▶ bng #1  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `modrand` — gibt bei Modulo 0 einen Bang auf einen zufälligen Outlet · Inlets: 0: Zählerwert
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `5 0 0 1 Input\ number\ (>=\ 0) - - 0`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×3
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `tempo 120 1`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `5 0 100 1 Modulo\ value - - 0`
- `5 0 0 1 Number\ of\ outlets\ (1\ to\ 4) - - 0`
- `modrand 4 4`

