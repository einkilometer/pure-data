# line~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line~-help.pd.txt#L1>

_45 Objekte · 12 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

see also:
- audio ramp generator
updated for Pd version 0.33
a single number jumps to value immediately if no value is priorly sent to the right outlet, f 45
right inlet sets next ramp time (cleared when ramp starts!), f 31
a pair of numbers starts a ramp (first value: destination , second: ramp time), f 38
<= click
float - set target value and start ramp.
stop - stop the ramp.
float - set next ramp time (cleared when ramp starts).
- audio ramp generator
signal - ramp values.
NONE
setting start , target and duration with two messages., f 28
DSP on/off
The [line~] object generates linear ramps whose levels and timing are determined by messages you send it. Note that the right inlet value (for ramp time in milliseconds) is cleared when the object receives a value in the left inlet (unlike other objects in Pd). Thus , if you don't reset a time in the right inlet before sending [line~] a float , it jumps immediately to the target value. You can also use a list of two floats to distribute the values over the inlets (as usual in Pd) , which keeps resetting the time ramp., f 85
"stop" message freezes [line~] at its current value
Note that the [line~] is always bound to audio block boundaries. This means it always starts a ramp in the beginning of an audio block and finishes it at the end of an audio block as well. If you want better precision with ramps that are shorter than an audio block or ramps that start and stop in the middle of an audio blocks you can use [vline~] , which also has a delay parameter to schedule different ramps., f 85

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „1 1000“
└─▶ line~ #2  (inlet 0: Zielwert)
    └─▶ snapshot~  (inlet 0: Signal)
        └─▶ floatatom #3  (inlet 0: Wert)

msg „2“
└─▶ line~ #2  (inlet 0: Zielwert)

msg „stop“
└─▶ line~ #2  (inlet 0: Zielwert)

msg „0“
└─▶ line~ #2  (inlet 0: Zielwert)

floatatom #13
└─▶ line~ #2  (inlet 1: Dauer in ms)

msg „0 5000“
└─▶ line~ #2  (inlet 0: Zielwert)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ snapshot~  (inlet 0: Signal)

msg „0 , 1 1000“
└─▶ line~ #2  (inlet 0: Zielwert)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

