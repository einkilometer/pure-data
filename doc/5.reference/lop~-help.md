# lop~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/lop~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/lop~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/lop~-help.pd.txt#L1>

_49 Objekte · 10 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

see also:
The filter is initialized to cut off frequencies above 100 Hz., f 32
- unfriendly filters
signal - audio signal to be filtered.
clear - clear filter's memory., f 36
signal - filtered signal.
1) float - rolloff frequency in Hz (default 0).
float or signal - rolloff frequency.
- 1-pole low pass filter.
<= click
<-- set cutoff frequency
<-- reinitialize internal state
updated for Pd version 0.54
[lop~] is a one-pole low pass filter with a specified rolloff frequency. The left inlet is the incoming audio signal. The right inlet is the cutoff frequency in cycles per second and can take a signal or float - if a float is given as in the example below , a slightly faster algorithm is used., f 74
Here's an example using a signal input to control the cutoff frequency., f 25
- 1-pole low pass filter

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „clear“
└─▶ lop~ 100  (inlet 0: Signal)
    └─▶ output~  (inlet 0: Signal)

noise~
└─▶ lop~ 100  (inlet 0: Signal)

hsl
└─▶ floatatom  (inlet 0: Wert)
    └─▶ lop~ 100  (inlet 1: Grenzfrequenz)
```

