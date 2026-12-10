# binops-other-tilde-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-tilde-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-tilde-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/binops-other-tilde-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 133 |
| Verbindungen | 69 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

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
    │   └─▶ snapshot~ #27  (inlet 0: Signal)
    └─▶ <=~ #66  (inlet 1: Schwelle)
        └─▶ snapshot~ #23  (inlet 0: Signal)

floatatom #26
└─▶ sig~ 10 #21  (inlet 0: Zahl)
    ├─▶ <~ #65  (inlet 0: Signal)
    └─▶ <=~ #66  (inlet 0: Signal)

r bang #29
├─▶ snapshot~ #32  (inlet 0: Signal)
│   └─▶ floatatom #33  (inlet 0: Wert)
└─▶ snapshot~ #36  (inlet 0: Signal)
    └─▶ floatatom #37  (inlet 0: Wert)

floatatom #34
└─▶ sig~ 5 #31  (inlet 0: Zahl)
    ├─▶ ==~ #67  (inlet 1: Schwelle)
    │   └─▶ snapshot~ #36  (inlet 0: Signal)
    └─▶ !=~ #68  (inlet 1: Schwelle)
        └─▶ snapshot~ #32  (inlet 0: Signal)

floatatom #35
└─▶ sig~ 10 #30  (inlet 0: Zahl)
    ├─▶ ==~ #67  (inlet 0: Signal)
    └─▶ !=~ #68  (inlet 0: Signal)

r bang #38
├─▶ snapshot~ #39  (inlet 0: Signal)
│   └─▶ floatatom #40  (inlet 0: Wert)
└─▶ snapshot~ #43  (inlet 0: Signal)
    └─▶ floatatom #44  (inlet 0: Wert)

floatatom #41
└─▶ sig~ 0.5  (inlet 0: Zahl)
    ├─▶ &&~ #69  (inlet 1: Signal B)
    │   └─▶ snapshot~ #43  (inlet 0: Signal)
    └─▶ ||~ #70  (inlet 1: Signal B)
        └─▶ snapshot~ #39  (inlet 0: Signal)

floatatom #42
└─▶ sig~ 1  (inlet 0: Zahl)
    ├─▶ &&~ #69  (inlet 0: Signal A)
    └─▶ ||~ #70  (inlet 0: Signal A)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `5 0 0 0 - - - 0` ×16
- `cos~`
- `abs~`
- `expr~`
- `cnv 5 570 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 570 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 570 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 570 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 570 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 570 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `>~` ×3
- `>=~` ×3
- `<~` ×4
- `<=~` ×3
- `==~` ×3
- `!=~` ×3
- `&&~` ×3
- `||~` ×3
- `cnv 1 830 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `loadbang`
- `metro 100`
- `s bang`
- `r bang` ×6
- `sig~ 10` ×3
- `sig~ 5` ×3
- `snapshot~` ×10
- `6 0 0 0 - - - 0` ×8
- `\; pd dsp \$1` ×2
- `set-dsp-tgl` ×2
- `sig~ 2 5, f 9`
- `10 0 0 0 - - - 0` ×2
- `sig~ 3 5`
- `sig~ 2 9`
- `>=~ 5`
- `clip~`
- `>~ 5`
- `+~`
- `>`
- `sig~ 0.5`
- `sig~ 1`

