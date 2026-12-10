# binops-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-help.pd.txt#L1>

_101 Objekte · 51 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

see also:
set left and right inputs here
bang - output the operation on the previously set values.
float - the result of the operation., f 58
- add two numbers., f 66
- subtract two numbers., f 66
- multiply two numbers., f 66
- divide two numbers., f 66
- maximum (highest) value of two numbers., f 66
- minimum (lowest) value of two numbers., f 66
float - set value to the left side of operation and output.
float - set value to the right side of operation., f 58
- calculate logarithms (input , base)., f 66
- calculate power function (base , exponent)., f 66
1) float -
initialize value of right inlet (default 'e' for [log] , 0 otherwise)., f 44
Control rate binary (two-input) operators:
click =>
These binary operators perform the 4 arithmetic functions ([+] , etc) , output the minimum or maximum of two numbers ([min] , [max]) and perform logarithms ([log]) and power function ([pow]). All of these objects take a bang message to evaluate the operation with the previously set values and an argument to set the right input value., f 58
updated for Pd version 0.54
- control binary operators
(etc.) - signal versions
(etc.) - unary operators
(etc.) - other binary operators
(etc.) - trigonometric functions
As in the signal versions ; - [log] takes a base value via an argument or the right inlet but defaults to "e". A 0 or negative left input gives -1000 as the result ; - [pow] has protection against NaNs (they become 0) , and it raises a number on the left inlet to a numeric power (given by the right inlet or argument)., f 48
Initializing right input with an -----> argument, f 14
As usual in Pd , you can send a list so that values get spread into the inlets., f 35

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #13
└─▶ t b f  (inlet 0: Wert)
    ├─▶ + #17  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #29  (inlet 0: Wert)
    ├─▶ min #22  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #12  (inlet 0: Wert)
    ├─▶ max #21  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #16  (inlet 0: Wert)
    ├─▶ / #20  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #11  (inlet 0: Wert)
    ├─▶ * #19  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #10  (inlet 0: Wert)
    ├─▶ - #18  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #28  (inlet 0: Wert)
    ├─▶ log #43  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #42  (inlet 0: Wert)
    ├─▶ pow #44  (inlet 0: Basis (heiß))
    │   └─▶ floatatom #41  (inlet 0: Wert)
    ├─▶ + #17  (inlet 1: Summand (kalt))
    ├─▶ - #18  (inlet 1: Subtrahend (kalt))
    ├─▶ * #19  (inlet 1: Faktor (kalt))
    ├─▶ / #20  (inlet 1: Divisor (kalt))
    ├─▶ max #21  (inlet 1: Vergleichswert (kalt))
    ├─▶ min #22  (inlet 1: Vergleichswert (kalt))
    ├─▶ log #43  (inlet 1)
    └─▶ pow #44  (inlet 1: Exponent (kalt))

floatatom #23
├─▶ + #17  (inlet 0: Wert (heiß))
├─▶ - #18  (inlet 0: Wert (heiß))
├─▶ * #19  (inlet 0: Wert (heiß))
├─▶ / #20  (inlet 0: Wert (heiß))
├─▶ max #21  (inlet 0: Wert (heiß))
├─▶ min #22  (inlet 0: Wert (heiß))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

