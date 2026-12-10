# binops-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-tilde-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 135 |
| Verbindungen | 69 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

see also:
1) float -
- add two numbers., f 68
- multiply two numbers., f 68
- maximum (highest) value of two numbers., f 68
- minimum (lowest) value of two numbers., f 68
- logarithms: takes input on the left and base on the right., f 68
- subtract the left input number by the right input value., f 68
- divide the left input number by the right input value., f 68
- power: takes input on the left and value to raise to on the right., f 68
signal(s) - one or more channels to the left side of operation., f 64
signal(s) - one or more channels to the right side of operation., f 64
signal(s) - one or more channels with the result of the operation., f 66
initializes right inlet's value and impedes signal connections (default: 'e' for [log~] , '0' otherwise).
float -
sets right side value (only floats are possible if an argument is given).
Audio rate binary (two-input) operators:
click =>
These objects combine two signals as above , or , if you give a numeric argument , the right inlet only takes floats (no signals) and the argument initializes the right inlet value , see below:, f 36
DSP on/off
value summed to all channels, f 16
All of these objects work with multichannel signals. If both inputs have the same amount of channels , then operations are done at each corresponding channels. In case the numbers mismatch , the input with less channels wraps around and copy the first channels until reaching the number of channels of the other input. This is especially useful when you have a single channel value (or a float) to apply an operation to every channel in a multisignal connection., f 69
DSP on/off
mutichannel signal support ----------->, f 20
These objects perform the 4 arithmetic functions ([+~] , etc) , output the minimum or maximum of two numbers ([min~] , [max~]) , or perform logarithms and exponentiation ([log~] , [pow~])., f 62
[pow~] raises a signal to a numeric power given by the right inlet or a creation argument. The inputs may be positive , zero , or negative. WARNING: it's easy to generate "infinity" , but there' a protection against NaNs (they become 0)., f 62
updated for Pd version 0.54
(etc.) - control rate versions
- signal binary operators
(etc.) - signal unary operators
[log~] computes the logarithm of the left inlet to the base 'e' (about 2.718) or to another base specified by the right inlet or a creation argument. A 0 or negative left input gives -1000 as the result., f 62
(etc.) - other binops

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

floatatom #11
└─▶ +~ 5  (inlet 1: Summand)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ s bang  (inlet 0: Nachricht)

r bang #23
├─▶ snapshot~ #26  (inlet 0: Signal)
│   └─▶ floatatom #27  (inlet 0: Wert)
└─▶ snapshot~ #30  (inlet 0: Signal)
    └─▶ floatatom #31  (inlet 0: Wert)

floatatom #28
└─▶ sig~ 5 #25  (inlet 0: Zahl)
    ├─▶ +~ #0  (inlet 1: Summand)
    │   └─▶ snapshot~ #30  (inlet 0: Signal)
    └─▶ -~ #1  (inlet 1: Subtrahend)
        └─▶ snapshot~ #26  (inlet 0: Signal)

floatatom #29
└─▶ sig~ 10 #24  (inlet 0: Zahl)
    ├─▶ +~ #0  (inlet 0: Signal)
    └─▶ -~ #1  (inlet 0: Signal)

r bang #32
├─▶ snapshot~ #35  (inlet 0: Signal)
│   └─▶ floatatom #36  (inlet 0: Wert)
└─▶ snapshot~ #39  (inlet 0: Signal)
    └─▶ floatatom #40  (inlet 0: Wert)

floatatom #37
└─▶ sig~ 5 #34  (inlet 0: Zahl)
    ├─▶ *~ #41  (inlet 1: Faktor)
    │   └─▶ snapshot~ #39  (inlet 0: Signal)
    └─▶ /~ #42  (inlet 1: Divisor)
        └─▶ snapshot~ #35  (inlet 0: Signal)

floatatom #38
└─▶ sig~ 10 #33  (inlet 0: Zahl)
    ├─▶ *~ #41  (inlet 0: Signal)
    └─▶ /~ #42  (inlet 0: Signal)

r bang #43
├─▶ snapshot~ #46  (inlet 0: Signal)
│   └─▶ floatatom #47  (inlet 0: Wert)
└─▶ snapshot~ #50  (inlet 0: Signal)
    └─▶ floatatom #51  (inlet 0: Wert)

floatatom #48
└─▶ sig~ 5 #45  (inlet 0: Zahl)
    ├─▶ max~ #52  (inlet 1: Signal)
    │   └─▶ snapshot~ #50  (inlet 0: Signal)
    └─▶ min~ #53  (inlet 1: Signal)
        └─▶ snapshot~ #46  (inlet 0: Signal)

floatatom #49
└─▶ sig~ 10 #44  (inlet 0: Zahl)
    ├─▶ max~ #52  (inlet 0: Signal)
    └─▶ min~ #53  (inlet 0: Signal)

r bang #54
├─▶ snapshot~ #57  (inlet 0: Signal)
│   └─▶ floatatom #58  (inlet 0: Wert)
└─▶ snapshot~ #61  (inlet 0: Signal)
    └─▶ floatatom #62  (inlet 0: Wert)

floatatom #59
└─▶ sig~ 5 #56  (inlet 0: Zahl)
    ├─▶ pow~ #63  (inlet 1: Exponent)
    │   └─▶ snapshot~ #57  (inlet 0: Signal)
    └─▶ log~ #64  (inlet 1)
        └─▶ snapshot~ #61  (inlet 0: Signal)

floatatom #60
└─▶ sig~ 10 #55  (inlet 0: Zahl)
    ├─▶ pow~ #63  (inlet 0: Signal)
    └─▶ log~ #64  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `+~` ×4
- `-~` ×3
- `*~` ×3
- `/~` ×3
- `max~` ×3
- `min~` ×3
- `+~ 5` ×2
- `+`
- `5 0 0 0 - - - 0` ×16
- `cos~`
- `abs~`
- `log~` ×3
- `pow~` ×3
- `expr~`
- `cnv 5 570 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 570 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 570 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 570 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 570 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 570 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 830 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `loadbang`
- `metro 100`
- `s bang`
- `r bang` ×6
- `sig~ 10` ×4
- `sig~ 5` ×4
- `snapshot~` ×10
- `6 0 0 0 - - - 0` ×8
- `\; pd dsp \$1` ×2
- `set-dsp-tgl` ×2
- `sig~ 2 5, f 9`
- `10 0 0 0 - - - 0` ×2
- `sig~ 3 5`
- `sig~ 2 9`
- `clip~`
- `>~`

