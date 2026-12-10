# sig~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sig~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sig~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sig~-help.pd.txt#L1>

_55 Objekte · 21 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

<= Scroll to set value, f 12
DSP on/off
see also:
- convert numbers to signals
float - number to convert to signal.
1) list - initially converted values.
signal(s) - converted signal(s).
(number depends on number of arguments)
<= click
- convert numbers to signals
You can only convert one float per block , for a more sophisticated conversion in between blocks you can use [vline~]
<--
[sig~] object converts numbers to an audio signal. In this example , the [snapshot~] converts it back again., f 54
An argument initializes the signal value. More arguments generate multichannel signals , see below:, f 30
More than one argument initializes numeric values in a multichannel signal connection , where the number of signals depends on the number of arguments. Inlets for float input are created for all channels and a list input also spreads the values into inlets as it's common in Pd., f 49
DSP on/off
updated for Pd version 0.56

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #4
└─▶ sig~ #3  (inlet 0: Zahl)
    └─▶ snapshot~ #0  (inlet 0: Signal)
        └─▶ floatatom #1  (inlet 0: Wert)

loadbang
└─▶ metro 200  (inlet 0: Start/Stopp (ungleich 0 startet))
    ├─▶ snapshot~ #0  (inlet 0: Signal)
    └─▶ snapshot~ #10  (inlet 0: Signal)
        └─▶ floatatom #12  (inlet 0: Wert)

floatatom #11
└─▶ sig~ 10  (inlet 0: Zahl)
    └─▶ snapshot~ #10  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

