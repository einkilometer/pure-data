# osc~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/osc~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/osc~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/osc~-help.pd.txt#L1>

_54 Objekte · 9 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

see also:
- cosine wave oscillator
set frequency
- cosine wave oscillator
signal - cosine waveform (in the range of -1 to 1)., f 54
signal -
float -
phase cycle reset (from 0 to 1)., f 46
frequency value in Hz., f 46
1) float - initial frequency value in Hz (default 0).
<= click
<-- reset phase
(note it also takes signals), f 14
Up to version 0.54 , [osc~] relied on a 512-point cosine table , which was adequate for most "computer music" applications in the 90s with a signal-to-noise ratio of about 110 dB. The default table size is now increased to 2048 points , improving signal-to-noise by an additional 36 dB. To get the original 512-point tables you can run Pd with compatibility level set to 0.54., f 56
(old table size)
(new table size)
compatibility note (open):, f 13
<-- argument sets initial frequency
updated for Pd version 0.55
The [osc~] object outputs a cosine wave. The frequency input can be either a float or a signal. The right inlet resets the phase with values from 0 to 1 (where '1' is the same as '0' and '0.5' is half the cycle)., f 67

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom
└─▶ osc~ 440  (inlet 0: Frequenz)
    ├─▶ output~  (inlet 0: Signal)
    └─▶ tabwrite~ \$0-osc  (inlet 0: Start-Bang)

msg „0“
└─▶ osc~ 440  (inlet 1)

msg „0.5“
└─▶ osc~ 440  (inlet 1)

sig~ 440
└─▶ osc~ #13  (inlet 0: Frequenz)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ \$0-osc  (inlet 0: Start-Bang)
```

