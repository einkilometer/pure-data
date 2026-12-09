# tempo-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 13 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Beat Length
Outputs a steady stream of bangs
at the set beats per minute
each beat length division (multiple)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl „Go“
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ floatatom „Counter“  (inlet 0: Wert)
    ├─▶ floatatom „ms“  (inlet 0: Wert)
    └─▶ bng „Bang“  (inlet 0: beliebige Nachricht → Bang)

msg „0.25“
└─▶ tempo 120 1  (inlet 2: Taktart (kalt))
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ floatatom „Counter“  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom „ms“  (inlet 0: Wert)  … bereits oben
    └─▶ bng „Bang“  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

floatatom „BPM“
└─▶ tempo 120 1  (inlet 1: BPM (kalt))
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ floatatom „Counter“  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom „ms“  (inlet 0: Wert)  … bereits oben
    └─▶ bng „Bang“  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „1“
└─▶ tempo 120 1  (inlet 2: Taktart (kalt))
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ floatatom „Counter“  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom „ms“  (inlet 0: Wert)  … bereits oben
    └─▶ bng „Bang“  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty Go 0 -9 0 12 #fcfcfc #000000 #000000`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `tempo 120 1`
- `0.25`
- `5 0 0 2 BPM - - 0`
- `1`
- `5 0 0 3 Counter - - 0`
- `bng 15 250 50 0 empty empty Bang\ on\ start 0 25 0 12`
- `5 0 0 3 ms - - 0`

