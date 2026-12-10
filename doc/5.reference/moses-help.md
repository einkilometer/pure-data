# moses-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/moses-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/moses-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/moses-help.pd.txt#L1>

_32 Objekte · 4 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

- part a stream of numbers
updated for Pd version 0.33
- part a stream of numbers
float - number to be parted., f 48
float - set control value., f 48
float - input number if less than control value.
float - input number if equal or higher than control
1) float - set initial control value (default 0).
<= click
see also:
The [moses] object takes numbers and outputs them at left
<-- creation argument initializes the value and the

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #6
└─▶ moses 10  (inlet 0: Wert)
    ├─▶ floatatom #5  (inlet 0: Wert)
    └─▶ floatatom #1  (inlet 0: Wert)

floatatom #7
└─▶ moses 10  (inlet 1: Schwelle (kalt))
```

