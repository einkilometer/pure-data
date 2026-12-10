# vline~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vline~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vline~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vline~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 135 |
| Verbindungen | 74 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 6 |

## Beschreibung

see also:
- high-precision audio ramp generator
ramp up
ramp down
jump down
right inlet sets next delay time (cleared when ramp starts!), f 32
<= click
float - set target value and start ramp.
float - set next ramp time (cleared when ramp starts).
signal - ramp values.
NONE
- high-precision audio ramp generator
stop - stops the ramp.
float - sets delay time.
"stop" message freezes [vline~] at its current value
DSP on/off
Like [line~] , note that the middle and right inlet (that sets the time and delay) get cleared after the ramp starts (this is unlike other inlets in Pd). Thus , if you resend [vline~] a float without priorly resetting a ramp time and delay , it jumps immediately to the target value. A list up to three floats distributes the values over the inlets , as usual in Pd., f 78
Any number of future ramps may be scheduled and [vline~] will remember them and execute them in order. You can do that by sending different lists in single messagebox. They must be specified in increasing order of initial delay however , since a segment cancels all planned segments at any future time., f 78
middle inlet sets next ramp time (cleared when ramp starts!), f 32
!!! BUG: [vline~] objects inside reblocked subpatches can have slightly incorrect timing !!!
<-- start metronome, f 9
click -->
With immediate jumps (0 length lines) you can use [vline~] to sort of convert floats to signals with more precision than [sig~] , by making transitions in the middle of a block , and you can also convert more than one float to a signal within a block. In the example below we convert floats to signals for every sample. Note that [sig~] will only catch the value of the last received float and keep it., f 50
The example below uses [vline~] to generate an impulse , which is a single sample with a value of '1' followed by zeros again. We do this by having an immediate jump and then having another immediate jump back to zero delayed by a sample. On the left we use the delay schedule and calculate the delay of one sample in ms. On the right we use [delay] to delay the message by a sample externally., f 56
Example on how to generate an impulse, f 19
Example on how to use [vline~] to convert floats to samples with more precision than [sig~], f 31
Here we first have an immediate jump to 0 and start a new ramp from it to 1 in 0.5 ms., f 23
Note that the ramp up doesn't start at 0 but at the 1st increment step., f 23
one sample delay
This is more problematic when you try to set a start point to a ramp , like you can do with [line~]., f 45
Below we deal with this situation by delaying the following ramps after the start point by one sample with [delay]., f 39
Another strategy is to use [delay]
Test different delay times, f 14
We can see that a half sample delay interpolates the result., f 36
Below we can compare a sub sample delay and see the effect on the output. The object is generating an integer increment ramp over the span of an audio block (considering a sample rate of 48Khz)., f 43
Another known issue: Unlike [line~] , [vline~] immediately jumps to the first increment when triggered. This is a knowingly unfortunate design (aka bug) and probably ok for most cases. Since ramps are always one sample too short , a line of 1 sample duration is the same as a 0 length (immediate jump). This may eventually be fixed , but for the meantime you can add a one sample delay when starting a ramp , if you really need it to start at the current value., f 57
Sub-sample accuracy: In the above example , we don't see our ramp reach the value of '1' , which would be the end of the first ramp and the start of the next one. This is because this point lies in between samples and [vline~] has sub-sample accuracy , in which it interpolates accordingly. Check another example below., f 51
The [vline~] object generates linear ramps like [line~] , but ramps may start and stop within blocks and even between audio samples (in which case the output is interpolated accordingly). It takes a target value , a time interval in milliseconds to reach it and an initial delay (also in ms). This object can also convert float to signals with more preciosion than [sig~] (see [pd details] below). Unlike [line~] , it starts incrementing right away (also see [pd details] below)., f 78
note: times (2000 , 3000 , 4000) are cumulative , not incremental, f 63
ramp up , wait , jump down , wait , ramp up again , jump down again, f 63
Open subpacth for more details and information:, f 24
updated for Pd version 0.56-3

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

msg „stop“
└─▶ vline~ #9  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    └─▶ snapshot~  (inlet 0: Signal)
        └─▶ floatatom #1  (inlet 0: Wert)
            └─▶ hsl  (inlet 0: Wert)

msg „0“
└─▶ vline~ #9  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)

msg „0 1000“
└─▶ vline~ #9  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)

floatatom #14
└─▶ vline~ #9  (inlet 2)

floatatom #15
└─▶ vline~ #9  (inlet 1)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „1 1000 , 0 0 2000 , 1 1000 3000 , 0 0 40“
└─▶ vline~ #9  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)

loadbang
└─▶ metro 25  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ snapshot~  (inlet 0: Signal)

msg „1 1000“
└─▶ vline~ #9  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
```

## Objekte

- `snapshot~`
- `8 0 0 0 - - - 0`
- `stop`
- `0` ×4
- `line`
- `line~`
- `vline~` ×11
- `0 1000`
- `5 0 0 0 - - - 0` ×4
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #9f9f9f #000000 0`
- `\; pd dsp \$1`
- `set-dsp-tgl`
- `sig~` ×2
- `bng 20 250 50 0 empty empty empty 17 7 0 10 #dcdcdc #000000 #000000`
- `random 100`
- `print~ SIG`
- `print~ VLINE`
- `metro 1 1 samps`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `1` ×2
- `delay 1 1 samp` ×4
- `print~` ×6
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000` ×5
- `t b b`
- `samplerate~` ×2
- `12 0 0 0 - - - 0` ×2
- `expr 1000/$f1` ×2
- `f`
- `1 \, 0 0 \$1`
- `loadbang` ×3
- `1 0.5 0 \, 0 0.5 0.5`
- `0 \, 1 0.5 0`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1` ×2
- `b`
- `pack f 10 f`
- `pack f 10`
- `list`
- `trigger bang float`
- `0.5`
- `0 \, 64 1.33333 \, 0 0 1.33333`
- `1 1000 \, 0 0 2000 \, 1 1000 3000 \, 0 0 4000`
- `hsl 162 19 0 1 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `1 1000`
- `metro 25`

