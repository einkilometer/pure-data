# print~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/print~-help.pd.txt#L1>

_40 Objekte · 9 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

bang prints one vector
see also:
NONE, f 5
bang - print one block on terminal window.
float - sets and prints number of blocks on terminal window.
1) symbol - symbol prefix (default: "print~").
- print out one or more "blocks".
signal(s) - input to print on terminal window.
<= click
The [print~] object takes a signal input and prints one or more blocks (or 'vectors') out when you send it a bang or a number. By default a block is 64 samples long., f 63
float sets number of successive vectors to print, f 20
optional symbol argument gives it a different prefix (default "print~")., f 38
- print out one or more "blocks"
DSP on/off
Updated for Pd version 0.56
Multichannel connections are supported , in which case we have blocks for each channel described as "channel 1" , "channel 2" and so on..., f 29

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „2“
└─▶ floatatom  (inlet 0: Wert)
    └─▶ print~ phasor  (inlet 0: Signal)

phasor~ 1000
└─▶ print~ phasor  (inlet 0: Signal)

bng #12
└─▶ print~ phasor  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

noise~
└─▶ snake~ in  (inlet 0: Signal)
    └─▶ print~ Multichannel-Connections  (inlet 0: Signal)

osc~ 1
└─▶ snake~ in  (inlet 1)

bng #26
└─▶ print~ Multichannel-Connections  (inlet 0: Signal)
```

