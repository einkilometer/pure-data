# gate-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 5 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

0 = never , 1 = always
0.5 = half the time
Probabilistically let meesages through or not
Arg 1 is likelihood value

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ gate 0.5  (inlet 0: Bang)
        └─▶ bng  (inlet 0: beliebige Nachricht → Bang)

tgl „Toggle“
└─▶ gate 0.5  (inlet 1: Wahrscheinlichkeit 0..1)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

floatatom „Probability_(0-1)“ [0–1]
└─▶ gate 0.5  (inlet 1: Wahrscheinlichkeit 0..1)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `gate` — lässt Bangs zufällig mit Wahrscheinlichkeit p durch · Inlets: 0: Bang · 1: Wahrscheinlichkeit 0..1
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tempo 120 0.25`
- `tgl 15 0 empty empty empty 17 7 0 10 -262144 -1 -1 0 1`
- `tgl 15 0 empty empty Toggle 0 -10 0 12 -204786 -1 -1 0`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 -262144 -1`
- `5 0 1 2 Probability_(0-1) - -`
- `gate 0.5`

