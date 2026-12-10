# czero_rev~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/czero_rev~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/czero_rev~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/czero_rev~-help.pd.txt#L1>

_117 Objekte · 52 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

Stuff to test it:
coefficient (real and imaginary part)
where y[n] is the output , x[n] the input , and a[n] the filter coefficient (all complex numbers). The filter is always stable., f 64
The transfer function is H(Z) = -a + Z^-1., f 64
see also:
real
complex
1-pole
1-zero
1-zero , reversed, f 8
summary of raw filters:, f 12
- user-friendly filters
- not so friendly
updated for Pd version 0.38
- complex one-zero "reverse" filter
signal -
signal to filter (real part)., f 49
signal -
signal to filter (imaginary part)., f 49
signal -
signal -
filter coefficient (imaginary part)., f 49
filter coefficient (real part)., f 49
clear -
set internal state (real and imaginary part)., f 49
clear internal state to zero (same as "set 0 0").
1) list - real and imaginary part of coefficient (default 0 0)., f 64
signal - filtered signal , imaginary part.
signal - filtered signal , real part.
set <float , float> -
<= click
- complex one-zero "reverse" filter
[czero_rev~] filters a complex audio signal (first two inlets) via a raw one-zero (non-reccursive) filter , whose coefficients are controlled by creation arguments or by another complex audio signal (remaining two inlets). The impulse response is that of "rzero" reversed in time., f 64
<-- creation arguments initialize filter
<-- filter coefficient (imaginary part)
<-- filter coefficient (real part)
<-- signal to filter (imaginary part)
<-- clear internal state (last samples) to zero
<-- signal to filter (real part)
Pd also provides a suite of user-friendly filters. This and other raw filters are provided for situations which the user-friendly ones can't handle. See Chapter 8 of http://msp.ucsd.edu/techniques.htm for an introduction to the necessary theory (click) -->, f 69
The action of [czero_rev~] is:
y[n] = -a[n] * x[n] + x[n-1]
<-- set internal state (real & imaginary parts)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

osc~ 100
└─▶ czero_rev~ 0.9 0.4  (inlet 0: Signal (Realteil))

msg „clear“
└─▶ czero_rev~ 0.9 0.4  (inlet 0: Signal (Realteil))

sig~ #3
└─▶ czero_rev~ 0.9 0.4  (inlet 1: Signal (Imaginärteil))

sig~ #4
└─▶ czero_rev~ 0.9 0.4  (inlet 2: Koeffizient)

sig~ #5
└─▶ czero_rev~ 0.9 0.4  (inlet 3)

msg „set 0.6 0.8“
└─▶ czero_rev~ 0.9 0.4  (inlet 0: Signal (Realteil))

bng
└─▶ Unterpatch #32  (inlet 0: je nach Inhalt)
```

