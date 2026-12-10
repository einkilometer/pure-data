# siginfo~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/siginfo~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/siginfo~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/siginfo~-help.pd.txt#L1>

_95 Objekte · 36 Verbindungen · Tiefe 2 · 6 Canvas-Ebene(n)_

## Beschreibung

see also:
bang -
output current signal information, f 46
list of keywords: dspstate , blocksize , channels , overlap , samplerate , samplespersecond, f 62
- get meta information about signal
(number of outlets , order and type depend on creation arguments), f 66
no args: single outlet that outputs routable messages
>0 args: one float outlet per argument
<= click
DSP on/off
- get meta information about signal
updated for Pd version 0.57
Information is output whenever the object receives a "bang" message , or when the DSP is turned on/off., f 67
<-- click (for correct values , you have to turn on DSP once)
This window sets an overlap ratio of 2 , so the samples per second are doubled., f 39
This window is downsampled by a factor of 2 , so the samplerate must be half of the parent patch., f 44
<-- click
This window can be switched on or off
The parent window can be switched on/off
The object takes a list of keywords for the information it reports:, f 67
without arguments , all information is output as routable messages, f 36
switching DSP on triggers output, f 49
switching DSP off will output only data including the dspstate, f 49
[siginfo~] reports the dspstate , blocksize , number of channels , overlap factor , samplerate and the number of samples processed per second (which is samplerate*blocksize) of the signal connected to it. Most information (with the exception of the number of channels) is the same for all signals within a window., f 67
reports on DSP on/off
only reports on DSP on
unknown keywords (like "help" here) are reported as "-1", f 32

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

osc~ 1
└─▶ siginfo~ dspstate blocksize channels overlap samplerate, f 60  (inlet 0: Signal)
    ├─▶ floatatom „dsp“  (inlet 0: Wert)
    ├─▶ floatatom „length“ #41  (inlet 0: Wert)
    ├─▶ floatatom „channels“ #42  (inlet 0: Wert)
    ├─▶ floatatom „overlap“  (inlet 0: Wert)
    └─▶ floatatom „sr“  (inlet 0: Wert)

sig~ 1 1 1
└─▶ siginfo~ #19  (inlet 0: Signal)
    └─▶ route channels blocksize, f 32  (inlet 0: Liste)
        ├─▶ floatatom „channels“ #20  (inlet 0: Wert)
        └─▶ floatatom „length“ #21  (inlet 0: Wert)

siginfo~ blocksize
└─▶ floatatom #30  (inlet 0: Wert)
    └─▶ bng #50  (inlet 0: beliebige Nachricht → Bang)

siginfo~ dspstate blocksize
├─▶ tgl  (inlet 0: 0/1)
│   └─▶ bng #28  (inlet 0: beliebige Nachricht → Bang)
└─▶ floatatom #46  (inlet 0: Wert)
    └─▶ bng #51  (inlet 0: beliebige Nachricht → Bang)

bng #52
└─▶ siginfo~ #19  (inlet 0: Signal)

bng #53
└─▶ siginfo~ dspstate blocksize channels overlap samplerate, f 60  (inlet 0: Signal)

bng #55
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

