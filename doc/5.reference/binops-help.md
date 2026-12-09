# binops-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 101 |
| Verbindungen | 51 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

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
    │   └─▶ floatatom #29  (inlet 0: Wert)  … bereits oben
    ├─▶ - #18  (inlet 1: Subtrahend (kalt))
    │   └─▶ floatatom #28  (inlet 0: Wert)  … bereits oben
    ├─▶ * #19  (inlet 1: Faktor (kalt))
    │   └─▶ floatatom #10  (inlet 0: Wert)  … bereits oben
    ├─▶ / #20  (inlet 1: Divisor (kalt))
    │   └─▶ floatatom #11  (inlet 0: Wert)  … bereits oben
    ├─▶ max #21  (inlet 1: Vergleichswert (kalt))
    │   └─▶ floatatom #16  (inlet 0: Wert)  … bereits oben
    ├─▶ min #22  (inlet 1: Vergleichswert (kalt))
    │   └─▶ floatatom #12  (inlet 0: Wert)  … bereits oben
    ├─▶ log #43  (inlet 1)
    │   └─▶ floatatom #42  (inlet 0: Wert)  … bereits oben
    └─▶ pow #44  (inlet 1: Exponent (kalt))
        └─▶ floatatom #41  (inlet 0: Wert)  … bereits oben

floatatom #23
├─▶ + #17  (inlet 0: Wert (heiß))
│   └─▶ floatatom #29  (inlet 0: Wert)  … bereits oben
├─▶ - #18  (inlet 0: Wert (heiß))
│   └─▶ floatatom #28  (inlet 0: Wert)  … bereits oben
├─▶ * #19  (inlet 0: Wert (heiß))
│   └─▶ floatatom #10  (inlet 0: Wert)  … bereits oben
├─▶ / #20  (inlet 0: Wert (heiß))
│   └─▶ floatatom #11  (inlet 0: Wert)  … bereits oben
├─▶ max #21  (inlet 0: Wert (heiß))
│   └─▶ floatatom #16  (inlet 0: Wert)  … bereits oben
├─▶ min #22  (inlet 0: Wert (heiß))
│   └─▶ floatatom #12  (inlet 0: Wert)  … bereits oben
├─▶ log #43  (inlet 0: Wert (heiß))
│   └─▶ floatatom #42  (inlet 0: Wert)  … bereits oben
└─▶ pow #44  (inlet 0: Basis (heiß))
    └─▶ floatatom #41  (inlet 0: Wert)  … bereits oben

floatatom #33
└─▶ min 20  (inlet 0: Wert (heiß))
    └─▶ floatatom #30  (inlet 0: Wert)

floatatom #34
└─▶ * 3  (inlet 0: Wert (heiß))
    └─▶ floatatom #32  (inlet 0: Wert)

floatatom #35
└─▶ + 3  (inlet 0: Wert (heiß))
    └─▶ floatatom #31  (inlet 0: Wert)

floatatom #50
└─▶ log 2  (inlet 0: Wert (heiß))
    └─▶ floatatom #46  (inlet 0: Wert)

floatatom #51
└─▶ pow 3  (inlet 0: Basis (heiß))
    └─▶ floatatom #47  (inlet 0: Wert)

floatatom [1–100]
└─▶ msg „1 \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ listbox  (inlet 0: Liste)
        ├─▶ / #65  (inlet 0: Wert (heiß))
        │   └─▶ floatatom #66  (inlet 0: Wert)
        ├─▶ + #69  (inlet 0: Wert (heiß))
        │   └─▶ floatatom #68  (inlet 0: Wert)
        └─▶ - #71  (inlet 0: Wert (heiß))
            └─▶ floatatom #70  (inlet 0: Wert)
```

## Objekte

- `+` ×4
- `+~`
- `min 20`
- `-` ×4
- `*` ×3
- `/` ×4
- `max` ×3
- `min` ×3
- `>`
- `5 0 0 0 - - - 0` ×15
- `8 0 0 0 - - - 0` ×8
- `t b f`
- `expr`
- `sin`
- `+ 3`
- `* 3`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `log` ×3
- `pow` ×3
- `cnv 1 800 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `log 2`
- `pow 3`
- `abs`
- `1 \$1`
- `5 1 100 0 - - - 0`
- `6 0 0 0 - - - 0`

