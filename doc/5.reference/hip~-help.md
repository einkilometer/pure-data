# hip~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/hip~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/hip~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/hip~-help.pd.txt#L1>

_43 Objekte · 5 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

updated for Pd version 0.44
Creation argument initializes cutoff frequency.
COMPATIBILITY NOTE: in Pd versions before 0.44 , the high-frequency output gain was incorrectly greater than one (usually only slightly so , but noticeably if the cutoff frequency was more than 1/4 the Nyquist frequency). This problem was fixed INCORRECTLY in pd 0.44-0 though 0.44-2 , and is now hopefully fixed since Pd 0.44-3. To get the old (0.43 and earlier) behavior , set "compatibility" to 0.43 in Pd's command line or by a message:, f 67
see also:
- unfriendly filters
signal - audio signal to be filtered.
clear - clear filter's memory., f 36
signal - filtered signal.
1) float - rolloff frequency in Hz (default 0).
float - cutoff frequency., f 36
- 1-pole/1-zero high pass filter.
<= click
<-- reinitialize internal state
<-- set cutoff frequency
[hip~] is a one-pole/one-zero high pass filter with a specified cutoff frequency. The left inlet is the incoming audio signal to filter. The right inlet sets cutoff frequency (at control rate only)., f 72
- 1-pole/1-zero high pass filter

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „clear“
└─▶ hip~ 2000  (inlet 0: Signal)
    └─▶ output~  (inlet 0: Signal)

noise~
└─▶ hip~ 2000  (inlet 0: Signal)

hsl
└─▶ floatatom  (inlet 0: Wert)
    └─▶ hip~ 2000  (inlet 1: Grenzfrequenz)
```

