# slop~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/slop~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/slop~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/slop~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 429 |
| Verbindungen | 297 |
| Verschachtelungstiefe | 3 |
| Canvas-Ebenen | 29 |

## Beschreibung

cutoff frequency in linear region
asymptotic downward cutoff frequency (for downward slews greater than maximum), f 41
asymptotic upward cutoff frequency (for upward slews greater than maximum), f 40
frequency of test oscillator
same envelope follower as in the peak meter example, f 26
"correct" the level by applying a gain calculated from the difference between the measured and desired level, f 27
hz
no change
limit
expand
compress
noise gate
See the HTML documentation (link on main page of this patch) for details.
Using [slop~] to make a compressor/expander/limiter
DSP on/off
max downward slope
max upward slope
The slew limiter is a filter whose cutoff frequency is infinite (so that the output follows the input exactly) unless the input varies from the previous output by more than the highest slope we allow (the slew limit) times the sample period (i.e. , the maximum variation allowed over the space of a sample). This limit is therefore in units of amplitude per sample. The number boxes specify amplitude change per second , which we divide by the sample rate to convert to the units needed by [slop~]., f 61
<- start metronome to graph output, f 18
Using [slop~] to make a slew limiter
DSP on/off
Here the maximum slope of the 100 Hz sinusoid is 200pi , about 628.3. Setting upward or downward slew limits below that will replace the waveform with straight line segments on the way up and/or down. See the HTML documentation (link on main page of this patch) for details., f 61
amplitude per second, f 10
One way to look at it is that we define a maximum amplitude jump limit , which slows the rising and falling of audio signals. On the example to the left we have immediate signal jumps that are slowed and smoothened by [slop~]., f 57
Now , instead of a fixed period of time that the change is smoothened , like what you get with [line~] and [vline~] , you get a fixed ramp step (or 'limit') no matter what the target point is. This means it has a fixed speed , whereas [line~] and [vline~] provide a fixed time., f 57
The input parameter is the step per sample. Hence , the speed is then defined as "amplitude per second" when you divide it by the sample rate , where a value of "1" means it takes one second to move from an amplitude value of 0 to 1 , but it will take half a second to move from 0 to 0.5 , test the values to the left., f 57
<- convert to control data
amplitude per sample, f 11
Envelope follower for use in peak metering
See the HTML documentation (link on main page of this patch) for more details., f 54
ms
decay speed
hz
A slew limiter can be used as a fast-rising envelope follower , useful for example in peak metering. In this example a short burst of sound is metered using both the [env~] follower (which measures an average over a time window) and a fast-rising envelope follower consisting of an [abs~] object (to rectify the signal) followed by a [slop~] object set to rise quickly (1e09 asymptotic rise speed , 0 up-slew needed to engage it) and with controllable decay (asymptotic downward speed controlled by a number box). There is no linear region at all so the linear cutoff frequency has no effect., f 54
The output is sampled using a [snapshot~] object. Both envelope followers are converted to dBFS for the IEM VU meter., f 54
When the pulse is very short (1 msec , for instance) the RMS meter acts badly but the [slop~]-driven one still shows the peak., f 54
Volume
<- turn on test pulse
see also ->
DSP on/off
set state (previously stored output)
jitter remover
Set the jitter range to zero to see the original signal and raise it to see smoothing., f 53
If you have a noisy sensor , one approach to smoothing it is to set slop~ up to only react to motion past a certain window. The linear frequency cutoff is set to zero so that the output only changes when the input strays by more than the maximum upward or downward slew., f 53
<-- start metronome to graph output, f 19
DSP on/off
jitter range (0 to 0.1)
Examples:
see also:
this window opens the html reference link via the [pdcontrol] object., f 25
signal - input signal to be filtered., f 46
set <float> - set state (previously stored output).
signal - cutoff frequency in linear region., f 46
signal - maximum downward slew of linear region.
signal - asymptotic downward cutoff frequency.
signal - maximum upward slew of linear region.
signal - filtered signal.
signal - asymptotic upward cutoff frequency.
1) float - cutoff frequency in linear region (default 0)., f 62
2) float - maximum downward slew of linear region (default 0)., f 62
3) float - asymptotic downward cutoff frequency (default 0)., f 62
4) float - maximum upward slew of linear region (default 0)., f 62
5) float - asymptotic upward cutoff frequency (default 0)., f 62
- slew-limiting / low-pass filter
<= click
The [slop~] object is a low-pass filter whose frequency response (i.e. , reaction speed) can vary according to the filter's state. It can be useful for slew limiting , dynamics processing (companders/limiters/noise gates) , and soft saturation. Examples below are explained in the HTML reference (linked above)., f 55
<- Open HTML reference
- slew-limiting / low-pass filter
DSP on/off
updated for Pd version 0.50-0
<-- start metronome to graph output, f 19
0
1
gate
attack
decay
sustain
release
Here we use [vline~] and [slop~] to make a non-linear ADSR envelope. This example is hopefully simple enough to not require more details in the HTML reference., f 43
This example uses [vline~] to schedule an attack and decay stage when receiving a gate on message. The sustain point is defined as a ratio of the gate value. The attack , decay and release time are defined in ms and are converted to values in Hz., f 43
maximum downward slew of linear region (slew limit in amplitude per sample), f 38
maximum upward slew of linear region (slew limit in amplitude per sample), f 36
<-- graph output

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

floatatom
└─▶ osc~ 110  (inlet 0: Frequenz)
    └─▶ slop~ 55 1e+09 0 1e+09 0, f 26  (inlet 0: Signal)
        └─▶ tabwrite~ \$0-graph  (inlet 0: Start-Bang)

tgl
└─▶ metro 500  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ \$0-graph  (inlet 0: Start-Bang)

floatatom [0–10000] #4
└─▶ slop~ 55 1e+09 0 1e+09 0, f 26  (inlet 1)

floatatom [0–10000] #5
└─▶ / 100 #9  (inlet 0: Wert (heiß))
    └─▶ slop~ 55 1e+09 0 1e+09 0, f 26  (inlet 2)

floatatom [0–10000] #6
└─▶ / 100 #8  (inlet 0: Wert (heiß))
    └─▶ slop~ 55 1e+09 0 1e+09 0, f 26  (inlet 4)

msg „set 0“
└─▶ slop~ 55 1e+09 0 1e+09 0, f 26  (inlet 0: Signal)

floatatom [0–10000] #11
└─▶ slop~ 55 1e+09 0 1e+09 0, f 26  (inlet 3)

floatatom [0–10000] #14
└─▶ slop~ 55 1e+09 0 1e+09 0, f 26  (inlet 5)

bng
└─▶ Unterpatch #29  (inlet 0: je nach Inhalt)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `5 0 0 0 - - - 0` ×8
- `tabwrite~ \$0-graph`
- `metro 500` ×5
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×6
- `5 0 10000 0 - - - 0` ×5
- `set 0`
- `/ 100` ×3
- `osc~ 440` ×3
- `line~` ×5
- `1 \, 0 500`
- `-0.25` ×2
- `*~` ×9
- `outlet~` ×3
- `tabwrite~ \$0-test-in`
- `r \$0-testpulse` ×2
- `s \$0-testpulse`
- `inlet` ×12
- `resize \$1`
- `s \$0-test-in`
- `s \$0-slop-out`
- `s \$0-compander-out`
- `20000`
- `r \$0-limit` ×4
- `r \$0-knee` ×2
- `r \$0-boost` ×4
- `r \$0-thresh` ×2
- `r \$0-ratio` ×2
- `t b b`
- `until`
- `+ 1`
- `0` ×4
- `tabwrite \$0-dynamic-curve, f 52`
- `moses` ×3
- `f` ×6
- `+` ×4
- `expr ($f1-$f2)*$f3`
- `max 0`
- `- 1`
- `-` ×2
- `t f b` ×5
- `b`
- `expr $f4 - ($f2-$f1)*($f2-$f1)/(4*$f3)`
- `102`
- `/ 2`
- `trigger float float, f 61`
- `float`
- `unpack f f f f f f`
- `set \$1` ×6
- `s \$0-speed-set`
- `s \$0-speed`
- `s \$0-thresh-set`
- `s \$0-thresh`
- `s \$0-ratio-set`
- `s \$0-ratio`
- `s \$0-boost-set`
- `s \$0-boost`
- `s \$0-knee-set`
- `s \$0-knee`
- `s \$0-limit-set`
- `s \$0-limit`
- `4 0 100 0 limit \$0-limit-set \$0-limit 0`
- `4 0 20 0 knee \$0-knee-set \$0-knee 0`
- `4 0 50 0 boost \$0-boost-set \$0-boost 0`
- `4 0 200 0 ratio \$0-ratio-set \$0-ratio 0`
- `4 0 100 0 thresh \$0-thresh-set \$0-thresh 0`
- `4 0 200 0 speed \$0-speed-set \$0-speed 0`
- `inlet~` ×3
- `slop~ 0 0 0 0 1e+09` ×2
- `r \$0-speed`
- `tabwrite~ \$0-slop-out`
- `abs~` ×2
- `tabread4~ \$0-dynamic-curve`
- `-~`
- `+~ 100`
- `dbtorms~`
- `rmstodb~`
- `tabwrite~ \$0-compander-out`
- `2000`
- `300`
- `hsl 100 15 0 1 0 0 empty empty Volume 32 9 0 12 #dcdcdc #000000 #000000 0 1` ×2

_… 100 weitere Objekt-Typen (siehe .pd.txt)_

