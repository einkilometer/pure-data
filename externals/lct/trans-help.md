# trans-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 12 |
| Verbindungen | 5 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Transpose (increment) the input value(s)
Will transpose either a number or a list of numbers
by the transpose amount constrained to the pitch set
The default pitch set is chromatic
Agument: Transpose amount , pitch set values
Pitch set (scale)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „1 2 3 4“
└─▶ trans 10  (inlet 0: Wert/Liste)
    └─▶ print trans-out  (inlet 0: beliebige Nachricht)

floatatom
└─▶ trans 10  (inlet 0: Wert/Liste)
    └─▶ print trans-out  (inlet 0: beliebige Nachricht)  … bereits oben

floatatom „Transpose“
└─▶ trans 10  (inlet 1: Transposition in Halbtönen)
    └─▶ print trans-out  (inlet 0: beliebige Nachricht)  … bereits oben

msg „0 2 4 5 7 9 11“
└─▶ trans 10  (inlet 2)
    └─▶ print trans-out  (inlet 0: beliebige Nachricht)  … bereits oben
```

**Beteiligte Klassen**

- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `print` — gibt Nachrichten im Pd-Konsolenfenster aus · Inlets: 0: beliebige Nachricht
- `trans` — transponiert einen Wert oder eine Liste um N Halbtöne · Inlets: 0: Wert/Liste · 1: Transposition in Halbtönen

## Objekte

- `1 2 3 4`
- `print trans-out`
- `5 0 0 0 - - - 0`
- `5 0 0 2 Transpose\ amount - - 0`
- `trans 10`
- `0 2 4 5 7 9 11`

