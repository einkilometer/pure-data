# unops-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unops-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unops-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unops-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 56 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

see also:
NONE, f 5
float - function result output.
float - input value to the function and output result.
- calculate absolute value function., f 66
- calculate exponential function (raise to the power of 'e')., f 66
- calculate square root function., f 66
- calculate remainder of "modulo 1" (wrap input between 0 and 1)., f 66
Control rate unary (one-input) operators:
<= click
updated for Pd version 0.54
-->
-->
These objects are unary (single inlet) control rate math functions , they include:, f 67
- control unary operators
(etc.) - binary arithmetic operators
(etc.) - other binary operators
(etc.) - trigonometric functions
(etc.) - signal rate versions
-->
Absolute value (turn negative values to positive), f 20
Square root -->
Wrap the input to a value between 0-1 , including negative numbers (where -0.2 maps to 0.8.), f 38
Exponential: raise the Euler number 'e' (about 2.718) to the power of the input value., f 39

## Ablauf

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #0
└─▶ abs #3  (inlet 0: Wert (heiß))
    └─▶ floatatom #17  (inlet 0: Wert)

floatatom #4
└─▶ wrap #5  (inlet 0: Wert)
    └─▶ floatatom #18  (inlet 0: Wert)

floatatom #15
└─▶ exp #2  (inlet 0: Wert (heiß))
    └─▶ floatatom #19  (inlet 0: Wert)

floatatom #16
└─▶ sqrt #1  (inlet 0: Wert (heiß))
    └─▶ floatatom #20  (inlet 0: Wert)
```

## Objekte

- `6 0 0 0 - - - 0` ×8
- `sqrt` ×3
- `exp` ×3
- `abs` ×3
- `wrap` ×3
- `abs~`
- `>`
- `expr`
- `+`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 585 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `sin`

