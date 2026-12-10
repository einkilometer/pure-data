# vsnapshot~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vsnapshot~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vsnapshot~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vsnapshot~-help.pd.txt#L1>

_28 Objekte · 4 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

updated for Pd version 0.47
see also:
(best to just use this instead)
- mal-designed snapshot~ extension , best not to use this, f 35
bang -
NONE, f 9
convert a signal to a float., f 46
float - the converted signal at every bang., f 54
- deluxe snapshot~
<= click
[vsnapshot~] is an attempt at making a version of [snapshot~] that trades off delay for time jitter control. The behavior is the same as [snapshot~] (it takes a bang and converts a signal to a float). The idea is that you can convert from an audio signal and get a specific value within an audio block depending on the exact time it receives a bang. Unfortunately it isn't fully correct and will be replaced by a more correct one in the future. Since this change will probably be incompatible with this object , it is probably best to avoid using it until it is working correctly., f 78
DSP on/off

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

noise~
└─▶ vsnapshot~ #11  (inlet 0: Signal)
    └─▶ floatatom  (inlet 0: Wert)

bng
└─▶ vsnapshot~ #11  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

