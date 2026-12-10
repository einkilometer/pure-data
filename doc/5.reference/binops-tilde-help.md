# binops-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-tilde-help.pd.txt#L1>

_135 Objekte · 69 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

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
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

