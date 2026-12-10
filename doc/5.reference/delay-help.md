# delay-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 93 |
| Verbindungen | 29 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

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

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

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

## Objekte

- `delay` ×2
- `del`
- `5 0 0 0 - - - 0` ×3
- `stop`
- `timer`
- `metro`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×13
- `delay 1000 1 msec`
- `tempo 0.5 msec`
- `1000`
- `tempo 2 permillisecond`
- `tempo 0.001 second`
- `text sequence`
- `cnv 1 690 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `pipe`
- `bng 25 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `delay 1 60 permin`
- `delay 1 1 sec`
- `delay 1 48000 samp`
- `delay 2 2 persec`
- `delay 0.0166667 1 min`
- `tempo \$1 permin`
- `delay 48000 1 samp`
- `delay 0`
- `realtime`
- `7 0 0 0 - - - 0`
- `t b b`

