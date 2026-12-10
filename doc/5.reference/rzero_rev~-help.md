# rzero_rev~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero_rev~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero_rev~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero_rev~-help.pd.txt#L1>

_83 Objekte · 17 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

Stuff to test it:
where y[n] is the output , x[n] the input , and a[n] the filter coefficient. The filter is always stable., f 56
y[n] = -a[n] * x[n] + x[n-1]
The transfer function is H(Z) = -a + Z^-1.
<= creation argument initializes filter coefficient
<= filter coefficient (may be a signal)
<= set internal state
<= clear internal state to zero
<= signal to filter
see also:
real
complex
1-pole
1-zero
1-zero , reversed, f 8
summary of raw filters:, f 12
- user-friendly filters
- not so friendly
real one-zero "reverse" filter
signal -
signal -
clear -
- real one-zero "reverse" filter.
real signal to filter., f 49
set <float> -
set internal state., f 49
clear internal state to zero (same as "set 0")., f 49
filter coefficient., f 49
signal - filtered signal.
1) float - filter coefficient (default 0)., f 43
<= click
updated for Pd version 0.38
[rzero_rev~] filters an audio signal (left inlet) via a raw one-zero (non-recursive) real filter , whose coefficient is controlled by a creation argument or by an audio signal (right inlet). The impulse response is that of [rzero~] reversed in time., f 68
The action of [rzero_rev~] is:, f 31
Pd also provides a suite of user-friendly filters. This and other raw filters are provided for situations which the user-friendly ones can't handle. See Chapter 8 of http://msp.ucsd.edu/techniques.htm for an introduction to the necessary theory (click) ->, f 69

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom
└─▶ rzero_rev~ 1  (inlet 1: Koeffizient)

osc~ 100
└─▶ rzero_rev~ 1  (inlet 0: Signal)

msg „clear“
└─▶ rzero_rev~ 1  (inlet 0: Signal)

msg „set 1“
└─▶ rzero_rev~ 1  (inlet 0: Signal)

bng
└─▶ Unterpatch #35  (inlet 0: je nach Inhalt)
```

