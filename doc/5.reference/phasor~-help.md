# phasor~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/phasor~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/phasor~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/phasor~-help.pd.txt#L1>

_53 Objekte · 9 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

see also:
updated for Pd version 0.33
- phase ramp generator
The right inlet resets the phase with values from 0 to 1 (where '1' is the same as '0' and '0.5' is half the cycle)., f 69
-1
0
1
the frequency
signal -
float -
phase cycle reset (from 0 to 1)., f 46
- phase ramp generator.
frequency value in Hz., f 46
signal - phase ramp (in the range of 0 to 1)., f 54
1) float - initial frequency value in Hz (default 0).
<= click
<-- graph the output, f 10
<-- specify frequency
<-- right inlet resets phase, f 15
<------- signal controlling
DSP on/off
The [phasor~] object outputs phase ramps whose values are from 0 to 1 and it repeats this cycle depending on the frequency input. It looks like a sawtooth signal but it's traditionally used for table lookup via [cos~] or [tabread4~]. The frequency input can be either a float or a signal. Positive frequency values generate upwards ramps and negative values generate downwards ramps., f 69
If used in conjunction with [cos~] you have an osicllator with access to the phase., f 22
This way you can implement phase modulation , check the help file of [cos~] for an example., f 26

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom [-100–100]
└─▶ phasor~ 21  (inlet 0: Frequenz)
    └─▶ tabwrite~ \$0-phasor  (inlet 0: Start-Bang)

msg „0“
└─▶ phasor~ 21  (inlet 1)

msg „0.5“
└─▶ phasor~ 21  (inlet 1)

sig~ 440
└─▶ phasor~ #15  (inlet 0: Frequenz)
    └─▶ cos~ #31  (inlet 0: Phasenindex)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ \$0-phasor  (inlet 0: Start-Bang)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

