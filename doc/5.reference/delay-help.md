# delay-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-help.pd.txt#L1>

_93 Objekte · 29 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

see also:
updated for Pd version 0.45
- tempo (float) and time unit (symbol) as in "tempo" message, f 30
set unit to 1/2 millisecond so that '1000' gives a delay of 500 msec (1/2 second)., f 42
same as 1 msec , so '1000' is a second.
this is the same as above.
These symbols can also be preceded by "per" (as in "permin" , "permsec" , etc.) In this case , 60 permin means 1/60 min (hence , the same as 'BPM')., f 50
start
cancel the delay
set delay time and start
- send a bang message after a time delay
Note that if the tempo is changed while the delay is in progress , the change takes effect to the remaining fraction of the delay., f 65
float -
bang -
- send a bang message after a time delay
stop -
stop the delay., f 46
float -
set delay time and start the delay., f 46
start the delay., f 46
tempo <float , symbol> -
set tempo value (float) and time unit symbol., f 46
bang - bang at a delayed time., f 54
set delay time for the next tempo., f 46
1) float - initial delay time (default 0)., f 54
2) float - tempo value (default 1)., f 54
3) symbol - time unit (default 'msec')., f 55
<= click
set delay time (only takes effect at the next tempo).
Delay times are in units of 1 millisecond by default , but you can change this with the second and third argument or with a "tempo" message (as in [timer] , [metro] and [text sequence]) , which set a tempo value and a time unit symbol. Possible symbols are:, f 94
- millisecond (msec for short) ; - seconds (sec) ; - minutes (min) ; - samples (samp), f 32
'samp' depends on the sample rate the patch is running, f 28
The [delay] object outputs a bang after a given delay time (via argument or right inlet). A bang starts the delay. A float specifies the time delay and starts it. If the delay is running and scheduled to output , sending a bang or a float cancels the previous setting and reschedules the output., f 94
<-- creation arguments: - delay time (float), f 54
<-- abbreviation
Here's a more traditionally musical way to set a one-second delay by using a "bpm" setting. So we have "tempo 60 permin" and "delay 1".
change bpm
Now for other ways to get a one second delay
Here we have yet another way you can set a one second delay , but it depends on the sample rate that Pd is running. We're assuming a 48000 sample rate, f 31
When [delay] receives a message it schedules a message for the future , even if the time delay is 0! Here we use [realtime] for a nondeterministic result of how long it actually takes., f 54
Check the 'Scheduling' section in Pd's manual , Chapter 2 , for more details on how Pd operates., f 54
<- open for more

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #2
└─▶ delay 1000 1 msec  (inlet 1: Verzögerung in ms (kalt))
    └─▶ bng #35  (inlet 0: beliebige Nachricht → Bang)

msg „stop“
└─▶ delay 1000 1 msec  (inlet 0: Bang)

bng #7
└─▶ delay 1000 1 msec  (inlet 0: Bang)

msg „tempo 0.5 msec“
└─▶ delay 1000 1 msec  (inlet 0: Bang)

msg „1000“
└─▶ floatatom #12  (inlet 0: Wert)
    └─▶ delay 1000 1 msec  (inlet 0: Bang)

msg „tempo 2 permillisecond“
└─▶ delay 1000 1 msec  (inlet 0: Bang)

msg „tempo 0.001 second“
└─▶ delay 1000 1 msec  (inlet 0: Bang)
```

