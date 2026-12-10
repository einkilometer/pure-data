# snapshot~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snapshot~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snapshot~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/snapshot~-help.pd.txt#L1>

_55 Objekte · 14 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

- convert a signal to a number on demand
signal in to take snapshots of
A 'set' message is provided for the (rare) situations where you might make a known change to the signal input , and then read snapshot's value before any ensuing signal computation., f 81
0.1 Hz cosine wave
bang -
NONE, f 9
convert a signal to a float., f 46
float/list - the converted signal(s) at every bang., f 54
- convert a signal connection to a numbers on demand
set <list> -
set a float value for each channel the next DSP block.
<= click
see also:
<-- take one snapshot
In the example below , a [snapshot~] object prints out the values of a low frequency cosine wave every time it is sent a bang message., f 83
This output updates each time bang is clicked above, f 26
<-- set value (which is reset next DSP block)
DSP on/off
mutichannel signal support:, f 20
DSP on/off
The object has support for multichannel connections , in which case it outputs a list of floats for each channel input., f 40
the set message also takes floats for each input channel, f 21
you can use [metro] for conversion at a constant rate, f 25
The [snapshot~] object takes a signal and converts it to a control value whenever it receives a bang in its left inlet. This object is particularly useful for monitoring outputs and has support for multichannel connections., f 81
updated for Pd version 0.56

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

osc~ 0.1
└─▶ snapshot~ #0  (inlet 0: Signal)
    └─▶ floatatom  (inlet 0: Wert)

msg „set 5 , bang“
└─▶ snapshot~ #0  (inlet 0: Signal)

bng
└─▶ snapshot~ #0  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

