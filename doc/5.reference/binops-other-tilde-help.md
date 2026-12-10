# binops-other-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-tilde-help.pd.txt#L1>

_133 Objekte · 69 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

see also:
1) float -
signal(s) - one or more channels to the left side of operation., f 64
signal(s) - one or more channels to the right side of operation., f 64
signal(s) - one or more channels with the result of the operation., f 66
float -
sets right side value (only floats are possible if an argument is given).
Other audio rate binary (two-input) operators:
- greater than comparison., f 66
- greater than or equal to comparison., f 66
- lesseer than comparison., f 66
- lesser than or equal to comparison., f 66
- equal to comparison., f 66
- not equal to comparison., f 66
initializes right inlet's value and impedes signal connections (default: '0').
- logical AND operator., f 66
- logical OR operator., f 66
click =>
These objects combine two signals as above , or , if you give a numeric argument , the right inlet only takes floats (no signals) and the argument initializes the right inlet value , see below:, f 45
DSP on/off
value summed to all channels, f 16
All of these objects work with multichannel signals. If both inputs have the same amount of channels , then operations are done at each corresponding channels. In case the numbers mismatch , the input with less channels wraps around and copy the first channels until reaching the number of channels of the other input. This is especially useful when you have a single channel value (or a float) to apply an operation to every channel in a multisignal connection., f 69
DSP on/off
mutichannel signal support ----------->, f 20
(etc.) - control rate versions
(etc.) - signal unary operators
updated for Pd version 0.57
(etc.) - binary operators
- other signal binary operators
These objects perform relational operators for signals and output 1 or 0 depending on whether the relation is true or false. Note that there are no signal versions for bitwise operators and [div]/[mod]. Also note that unlike [&&] and [!=] the signal versions take floats into aacount., f 67

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #1
└─▶ >~ 5  (inlet 1: Schwelle)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ s bang  (inlet 0: Nachricht)

r bang #11
├─▶ snapshot~ #14  (inlet 0: Signal)
│   └─▶ floatatom #15  (inlet 0: Wert)
└─▶ snapshot~ #18  (inlet 0: Signal)
    └─▶ floatatom #19  (inlet 0: Wert)

floatatom #16
└─▶ sig~ 5 #13  (inlet 0: Zahl)
    ├─▶ >~ #63  (inlet 1: Schwelle)
    │   └─▶ snapshot~ #18  (inlet 0: Signal)
    └─▶ >=~ #64  (inlet 1: Schwelle)
        └─▶ snapshot~ #14  (inlet 0: Signal)

floatatom #17
└─▶ sig~ 10 #12  (inlet 0: Zahl)
    ├─▶ >~ #63  (inlet 0: Signal)
    └─▶ >=~ #64  (inlet 0: Signal)

r bang #20
├─▶ snapshot~ #23  (inlet 0: Signal)
│   └─▶ floatatom #24  (inlet 0: Wert)
└─▶ snapshot~ #27  (inlet 0: Signal)
    └─▶ floatatom #28  (inlet 0: Wert)

floatatom #25
└─▶ sig~ 5 #22  (inlet 0: Zahl)
    ├─▶ <~ #65  (inlet 1: Schwelle)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

