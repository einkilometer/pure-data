# binops-other-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 128 |
| Verbindungen | 65 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

see also:
note these expect integer input , so 0.5 or -0.5 are truncated to '0' and not considered 'nonzero'.
- deprecated
- other binary operators
Other binary operators:
- greater than comparison., f 66
- greater than or equal to comparison., f 66
- lesseer than comparison., f 66
- lesser than or equal to comparison., f 66
- equal to comparison., f 66
- not equal to comparison., f 66
- integer division quotient., f 66
- integer division modulus (remainder)., f 66
- integer logical OR operator., f 66
- integer logical AND operator., f 66
- integer bitwise AND operator., f 66
- integer bitwise OR operator., f 66
- integer bitwise left shift operator., f 66
- integer bitwise right shift operator., f 66
bang - output the operation on the previously set values.
float - the result of the operation., f 58
1) float - initialize value of right inlet (default 0)., f 58
float - set value to the left side of operation and output.
float - set value to the right side of operation., f 58
click =>
left input
right input
Logical operators ->
updated for Pd version 0.47
[&&] ('and') outputs 1 if both inputs are nonzero and 0 otherwise., f 47
[||] ('or') outputs 1 if either one is nonzero.
[div] and [mod] do integer division , where [div] outputs the integer quotient and [mod] outputs the remainder (modulus). In addition the [%] operator (provided for back compatibility) is like [mod] but acts differently for negative inputs (and might act variously depending on CPU design)., f 62
All of these objects can have a creation argument to initialize the right inlet. They also take a bang message to evaluate the operation with the previously set values., f 49
Relational operators [>] (greater than) , [==] (equals) , [!=] (not equals) etc. output 1 or 0 depending on whether the relation is true or false. Unlike the others , these can deal with float input!, f 82
The bitwise operators [&] and [|] perform "and" and "or" on each bit of the inputs considered as binary integer numbers. the [>>] and [<<] objects perform left and right signed bit shifts. They also expect integer input and truncate float values., f 82
(etc.) - binary operators
(etc.) - unary operators
(etc) - trig functions
- signal versions

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #9
└─▶ t b f #10  (inlet 0: Wert)
    ├─▶ > #5  (inlet 0: Wert (heiß))
    │   └─▶ tgl #72  (inlet 0: 0/1)
    ├─▶ != #14  (inlet 0: Wert (heiß))
    │   └─▶ tgl #77  (inlet 0: 0/1)
    ├─▶ >> #13  (inlet 0: Wert)
    │   └─▶ floatatom #51  (inlet 0: Wert)
    ├─▶ << #12  (inlet 0: Wert)
    │   └─▶ floatatom #11  (inlet 0: Wert)
    ├─▶ <= #8  (inlet 0: Wert (heiß))
    │   └─▶ tgl #76  (inlet 0: 0/1)
    ├─▶ == #7  (inlet 0: Wert (heiß))
    │   └─▶ tgl #75  (inlet 0: 0/1)
    ├─▶ >= #6  (inlet 0: Wert (heiß))
    │   └─▶ tgl #74  (inlet 0: 0/1)
    ├─▶ | #4  (inlet 0: Wert A)
    │   └─▶ floatatom #49  (inlet 0: Wert)
    ├─▶ & #3  (inlet 0: Wert A)
    │   └─▶ floatatom #50  (inlet 0: Wert)
    ├─▶ < #0  (inlet 0: Wert (heiß))
    │   └─▶ tgl #73  (inlet 0: 0/1)
    ├─▶ & #3  (inlet 1: Wert B)
    │   └─▶ floatatom #50  (inlet 0: Wert)  … bereits oben
    ├─▶ | #4  (inlet 1: Wert B)
    │   └─▶ floatatom #49  (inlet 0: Wert)  … bereits oben
    ├─▶ << #12  (inlet 1: Stellen)
    │   └─▶ floatatom #11  (inlet 0: Wert)  … bereits oben
    ├─▶ >> #13  (inlet 1: Stellen)
    │   └─▶ floatatom #51  (inlet 0: Wert)  … bereits oben
    ├─▶ > #5  (inlet 1: Vergleichswert (kalt))
    │   └─▶ tgl #72  (inlet 0: 0/1)  … bereits oben
    ├─▶ >= #6  (inlet 1: Vergleichswert (kalt))
    │   └─▶ tgl #74  (inlet 0: 0/1)  … bereits oben
    ├─▶ == #7  (inlet 1: Vergleichswert (kalt))
    │   └─▶ tgl #75  (inlet 0: 0/1)  … bereits oben
    ├─▶ != #14  (inlet 1: Vergleichswert (kalt))
    │   └─▶ tgl #77  (inlet 0: 0/1)  … bereits oben
    ├─▶ <= #8  (inlet 1: Vergleichswert (kalt))
    │   └─▶ tgl #76  (inlet 0: 0/1)  … bereits oben
    └─▶ < #0  (inlet 1: Vergleichswert (kalt))
        └─▶ tgl #73  (inlet 0: 0/1)  … bereits oben

floatatom #27
└─▶ t b f #29  (inlet 0: Wert)
    ├─▶ mod #30  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #25  (inlet 0: Wert)
    ├─▶ div #28  (inlet 0: Wert (heiß))
    │   └─▶ floatatom #26  (inlet 0: Wert)
    ├─▶ mod #30  (inlet 1: Teiler (kalt))
    │   └─▶ floatatom #25  (inlet 0: Wert)  … bereits oben
    └─▶ div #28  (inlet 1: Divisor (kalt))
        └─▶ floatatom #26  (inlet 0: Wert)  … bereits oben

floatatom #33
├─▶ & #3  (inlet 0: Wert A)
│   └─▶ floatatom #50  (inlet 0: Wert)  … bereits oben
├─▶ | #4  (inlet 0: Wert A)
│   └─▶ floatatom #49  (inlet 0: Wert)  … bereits oben
├─▶ << #12  (inlet 0: Wert)
│   └─▶ floatatom #11  (inlet 0: Wert)  … bereits oben
├─▶ >> #13  (inlet 0: Wert)
│   └─▶ floatatom #51  (inlet 0: Wert)  … bereits oben
├─▶ > #5  (inlet 0: Wert (heiß))
│   └─▶ tgl #72  (inlet 0: 0/1)  … bereits oben
├─▶ >= #6  (inlet 0: Wert (heiß))
│   └─▶ tgl #74  (inlet 0: 0/1)  … bereits oben
├─▶ == #7  (inlet 0: Wert (heiß))
│   └─▶ tgl #75  (inlet 0: 0/1)  … bereits oben
├─▶ <= #8  (inlet 0: Wert (heiß))
│   └─▶ tgl #76  (inlet 0: 0/1)  … bereits oben
├─▶ < #0  (inlet 0: Wert (heiß))
│   └─▶ tgl #73  (inlet 0: 0/1)  … bereits oben
└─▶ != #14  (inlet 0: Wert (heiß))
    └─▶ tgl #77  (inlet 0: 0/1)  … bereits oben

floatatom #40
├─▶ div #28  (inlet 0: Wert (heiß))
│   └─▶ floatatom #26  (inlet 0: Wert)  … bereits oben
└─▶ mod #30  (inlet 0: Wert (heiß))
    └─▶ floatatom #25  (inlet 0: Wert)  … bereits oben

tgl #44
├─▶ && #1  (inlet 0: Wert A)
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

## Objekte

- `<` ×3
- `&&` ×3
- `||` ×3
- `&` ×3
- `|` ×3
- `>` ×3
- `>=` ×3
- `==` ×3
- `<=` ×3
- `5 0 0 0 - - - 0` ×2
- `t b f` ×3
- `7 0 0 0 - - - 0`
- `<<` ×3
- `>>` ×3
- `!=` ×3
- `== 0`
- `< 5`
- `div` ×3
- `mod` ×3
- `4 0 0 0 - - - 0` ×11
- `+`
- `div 3`
- `expr`
- `sin`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×12
- `%`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 620 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `abs`
- `>~`

