# biquad~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/biquad~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/biquad~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/biquad~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 59 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

Compare the value of the straight signal on the left with the value of the filtered signal on the right.
The filter's coefficients syntax (set via arguments or list input) is: fb1 fb2 ff1 ff2 ff3, f 51
set internal state (previous input samples), f 24
or clear memory (same as 'set 0 0').
list sets filter's parameters
signal - input signal to be filtered., f 59
clear - clear filter's memory buffer., f 58
signal - the filtered signal output.
1) list - initializes the 5 coefficients (fb1 fb2 ff1 ff2 ff3)., f 63
set <float , float> - set the last two input samples., f 71
list - list of filter coefficients (fb1 fb2 ff1 ff2 ff3).
- biquad 2nd order (2-pole/2-zero) filter
<= click
see also:
[biquad~] calculates the following difference equation:
this [biquad~] is a notch filter for fn = Pi/4 (= SR/8 = 6000Hz @48k), f 36
<-- user-friendly filters
<-- not friendly
raw filters -->
updated for Pd version 0.3
y[n] = fb1 * y[n-1] + fb2 * y[n-2] + ff1 * x[n] + ff2 * x[n-1] + ff3 * x[n-2], f 77
DSP on/off
Where y[n] is the output sample , y[n-1] is the last output sample and y[n-2] is the output previous to the last one. These samples are fedback , hence these are marked as 'fb' (standing for 'feedback') coefficients., f 85
x[n] is the input sample , x[n-1] is the last input sample and x[n-2] is the input previous to the last one. Hence these are marked as 'ff' (standing for 'feedforward') coefficients., f 85
- biquad 2nd order (2-pole/2-zero) filter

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

floatatom #2
└─▶ osc~ 5512.5  (inlet 0: Frequenz)
    ├─▶ env~ #3  (inlet 0: Signal)
    │   └─▶ floatatom #4  (inlet 0: Wert)
    └─▶ biquad~ 1.41407 -0.9998 1 -1.41421 1  (inlet 0: Signal)
        └─▶ env~ #0  (inlet 0: Signal)
            └─▶ floatatom #1  (inlet 0: Wert)

msg „1.41407 -0.9998 1 -1.41421 1“
└─▶ biquad~ 1.41407 -0.9998 1 -1.41421 1  (inlet 0: Signal)

msg „clear“
└─▶ biquad~ 1.41407 -0.9998 1 -1.41421 1  (inlet 0: Signal)

msg „set 0.5 0.4“
└─▶ biquad~ 1.41407 -0.9998 1 -1.41421 1  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `env~` ×2
- `8 0 0 0 - - - 0` ×2
- `5 0 0 0 - - - 0`
- `biquad~ 1.41407 -0.9998 1 -1.41421 1`
- `1.41407 -0.9998 1 -1.41421 1`
- `clear`
- `osc~ 5512.5`
- `\; pd dsp \$1`
- `set 0.5 0.4`
- `biquad~` ×2
- `cnv 1 602 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `rzero~`
- `cpole~`
- `rpole~`
- `rzero_rev~`
- `czero~`
- `czero_rev~`
- `lop~`
- `hip~`
- `bp~`
- `vcf~`
- `bob~`
- `fexpr~`
- `slop~, f 7`
- `set-dsp-tgl`

