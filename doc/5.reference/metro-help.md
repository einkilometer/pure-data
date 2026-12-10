# metro-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/metro-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/metro-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/metro-help.pd.txt#L1>

_77 Objekte · 23 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

nonzero number or "bang" to start
see also:
zero or "stop" to stop
this is the same as above.
A metronome at intervals of one beat at 120 beats per minute:, f 31
on/off
change tempo, f 6
- send a bang message periodically (a la metronome)
Note that if the tempo is changed while the metro is running , the change takes effect to the remaining fraction of the beat., f 62
- send a bang message periodically (a la metronome)
float -
bang -
stop -
tempo <float , symbol> -
set tempo value (float) and time unit symbol., f 46
start the metronome., f 46
non zero starts and zero stops the metronome., f 46
stop the metronome., f 46
float -
set metronome time for the next tempo., f 46
bang - bang at a periodic time., f 54
2) float - tempo value (default 1)., f 54
3) symbol - time unit (default 'msec')., f 55
1) float - initial metronome time (default 1)., f 54
<= click
- millisecond (msec for short) ; - seconds (sec) ; - minutes (min) ; - samples (samp), f 32
These symbols can also be preceded by "per" (as in "permin" , "permsec" , etc.) In this case , 60 permin means 1/60 min (hence , the same as 'BPM'). 'samps' depends on the sample rate the patch is running., f 52
<= arguments:
- delay time (float) , tempo (float) and time unit (symbol) as in "tempo" message., f 41
updated for Pd version 0.48
The [metro] object sends a series of bangs at regular time intervals. The left inlet takes a nonzero number or "bang" to start and 0 or 'stop' to stop it. The time is set via the right inlet or first argument. The default time unit is 1 millisecond but you can change this via the 2nd and 3rd argument or the "tempo" message (as in [timer] , [delay] and [text sequence]) , which set a different tempo number and a time unit symbol. Possible symbols are:, f 84
This example shows us how to implement a metronome with random time values. At each bang output , a new random time value is set. Note that in this case we have a loop and the time value takes effect right away for the current period., f 53
right inlet sets the time (if set between beats , it only takes effect in the next beat , unlike the tempo message).
set units to 1/2 millisecond so that a time of '1000' gives an interval of 500 msec (1/2 second)., f 54
same as 1 msec , so '1000' time results in a second.
change beat length
Note: "0" or less time/tempo values become "1"!, f 17

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #1
└─▶ metro 500 1 msec  (inlet 1: Intervall in ms (kalt))
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)

msg „1, f 2“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))

msg „0, f 2“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))

msg „stop“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))

tgl
└─▶ metro 1 120 permin, f 19  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #43  (inlet 0: beliebige Nachricht → Bang)

msg „0.5“
└─▶ expr 1/$f1  (inlet 0: variabler Eingang 1)
    └─▶ floatatom #22  (inlet 0: Wert)
        └─▶ metro 1 120 permin, f 19  (inlet 1: Intervall in ms (kalt))

msg „1“
└─▶ expr 1/$f1  (inlet 0: variabler Eingang 1)

msg „4“
└─▶ expr 1/$f1  (inlet 0: variabler Eingang 1)

floatatom #16
└─▶ msg „tempo \$1 permin“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ metro 1 120 permin, f 19  (inlet 0: Start/Stopp (ungleich 0 startet))

msg „tempo 0.5 msec“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

