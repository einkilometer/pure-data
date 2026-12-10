# trans-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans-help.pd.txt#L1>

_12 Objekte · 5 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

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

floatatom „Transpose“
└─▶ trans 10  (inlet 1: Transposition in Halbtönen)

msg „0 2 4 5 7 9 11“
└─▶ trans 10  (inlet 2)
```

