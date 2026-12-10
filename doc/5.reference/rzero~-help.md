# rzero~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/rzero~-help.pd.txt#L1>

_83 Objekte · 17 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

Stuff to test it:
where y[n] is the output , x[n] the input , and a[n] the filter coefficient. The filter is always stable., f 61
The transfer function is H(Z) = 1 - aZ^-1.
y[n] = x[n] - a[n] * x[n-1]
<= signal to filter
<= clear internal state to zero
<= set internal state
<= filter coefficient (may be a signal)
<= creation argument initializes filter coefficient
real
complex
1-pole
1-zero
1-zero , reversed, f 8
summary of raw filters:, f 12
- user-friendly filters
- not so friendly
updated for Pd version 0.38
see also:
signal -
signal -
clear -
real signal to filter., f 49
set <float> -
set internal state., f 49
clear internal state to zero (same as "set 0")., f 49
filter coefficient., f 49
signal - filtered signal.
1) float - filter coefficient (default 0)., f 43
- raw real-valued one-zero filter.
<= click
The action of [rzero~] is:
Pd also provides a suite of user-friendly filters. This and other raw filters are provided for situations which the user-friendly ones can't handle. See Chapter 8 of http://msp.ucsd.edu/techniques.htm for an introduction to the necessary theory (click) ->, f 69
[rzero~] filters an audio signal (left inlet) via a raw one-zero (non-recursive) real filter , whose coefficient is controlled by a creation argument or by an audio signal (right inlet)., f 64
- raw real-valued one-zero filter

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom
└─▶ rzero~ 1  (inlet 1: Koeffizient)

osc~ 100
└─▶ rzero~ 1  (inlet 0: Signal)

msg „clear“
└─▶ rzero~ 1  (inlet 0: Signal)

msg „set 1“
└─▶ rzero~ 1  (inlet 0: Signal)

bng
└─▶ Unterpatch #34  (inlet 0: je nach Inhalt)
```

