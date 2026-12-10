# biquad~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/biquad~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/biquad~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/biquad~-help.pd.txt#L1>

_59 Objekte · 10 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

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

