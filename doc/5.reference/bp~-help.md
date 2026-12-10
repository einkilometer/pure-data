# bp~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bp~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bp~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bp~-help.pd.txt#L1>

_49 Objekte · 7 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

The left inlet is the incoming audio signal , the middle control input sets center frequency and the right input sets "Q"., f 63
Listen to how the white noise input is filtered. The higher the Q , the more attenuation we have for frequencies besides the center frequency , so the less wide the frequency band is., f 38
see also:
updated for Pd version 0.46
- 2-pole band-pass filter
signal - input signal to be filtered., f 56
clear - clear filter's memory., f 55
signal - the filtered signal output., f 49
float - center frequency in Hz., f 49
float - Q (controls bandwidth)., f 49
1) float - initial center frequency in Hz (default 0).
2) float - initial Q (default 0).
<= click
- 2-pole band-pass filter
<-- reinitialize internal state
<-- Q (controls bandwidth)
NOTE: the maximum center frequency is sample rate divided by 6.28 , or about 12kHz at the "usual" rates - for a more general and stable (but slightly more CPU-expensive) filter , try [vcf~].
<-- center frequency in hertz
<-- arguments: frequency and Q
[bp~] passes a sinusoid at the center frequency at unit gain (approximately). Other frequencies are attenuated., f 63

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „clear“
└─▶ bp~ 500 10  (inlet 0: Signal)
    └─▶ output~  (inlet 0: Signal)

noise~
└─▶ bp~ 500 10  (inlet 0: Signal)

hsl #29
└─▶ floatatom  (inlet 0: Wert)
    └─▶ bp~ 500 10  (inlet 1: Mittenfrequenz)

hsl #30
└─▶ floatatom [1–50]  (inlet 0: Wert)
    └─▶ bp~ 500 10  (inlet 2: Q)
```

