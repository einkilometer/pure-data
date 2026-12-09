# metro-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/metro-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/metro-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/metro-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 77 |
| Verbindungen | 23 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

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
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „0, f 2“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „stop“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

tgl
└─▶ metro 1 120 permin, f 19  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #43  (inlet 0: beliebige Nachricht → Bang)

msg „0.5“
└─▶ expr 1/$f1  (inlet 0: variabler Eingang 1)
    └─▶ floatatom #22  (inlet 0: Wert)
        └─▶ metro 1 120 permin, f 19  (inlet 1: Intervall in ms (kalt))
            └─▶ bng #43  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „1“
└─▶ expr 1/$f1  (inlet 0: variabler Eingang 1)
    └─▶ floatatom #22  (inlet 0: Wert)  … bereits oben

msg „4“
└─▶ expr 1/$f1  (inlet 0: variabler Eingang 1)
    └─▶ floatatom #22  (inlet 0: Wert)  … bereits oben

floatatom #16
└─▶ msg „tempo \$1 permin“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ metro 1 120 permin, f 19  (inlet 0: Start/Stopp (ungleich 0 startet))
        └─▶ bng #43  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „tempo 0.5 msec“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „tempo 2 permillisecond“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „tempo 0.001 second“
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

bng #39
└─▶ metro 500 1 msec  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng #42  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

## Objekte

- `metro` ×3
- `5 0 0 0 - - - 0` ×4
- `1, f 2`
- `0, f 2`
- `stop`
- `timer`
- `metro 1 120 permin, f 19`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `delay`
- `0.5`
- `1`
- `4`
- `tempo \$1 permin`
- `tempo 0.5 msec`
- `tempo 2 permillisecond`
- `metro 500 1 msec`
- `tempo 0.001 second`
- `text sequence`
- `cnv 1 625 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `expr 1/$f1`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×3
- `expr random(500 \, 1001)`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`

