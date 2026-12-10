# delay-tilde-objects-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-tilde-objects-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-tilde-objects-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/delay-tilde-objects-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 123 |
| Verbindungen | 26 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

creation argument: name of delay line, f 18
1st argument: name of delay line, f 42
- writes a signal in a delay line
- read a signal from a delay line
1st argument: name of delay line, f 40
The delay time is always at least one sample and at most the length of the delay line (specified by a corresponding delwrite~)., f 46
input (delay time in ms)
2nd argument: length of delay line in msec (the maximum delay time in read objects), f 47
- read from a delay line with 4-point interpolation (for variable delay times), f 40
signal input (variable delay time in ms)
see also:
<= click
NONE, f 45
symbol -
signal -
signal input into the delay time., f 44
clear -
clear the delay time., f 44
delay line name., f 47
float -
length of delay line in msec (the maximum delay time in read objects)., f 47
symbol -
delay line name., f 29
float -
float -
- write in a delay line.
- read from a delay line.
signal -
delay time in ms (for [delread~])., f 44
signal -
delay time in ms (for [delread4~])., f 44
delayed signal., f 44
initial delay time in ms for [delread~] (default 0).
float -
set number of channels., f 47
channels <float> -
set number of input channels., f 44
--> a.k.a.:
[delread4~] implements a 4-point interpolating delay tap. The delay in milliseconds of the tap is specified by an incoming signal for variable delay times., f 46
-- old name of
The [delread~] and [delread4~] objects read from a delay line allocated in a [delwrite~] object with the same name. You can use more than one [delread~] and/or [delread4~] objects for the same [delwrite~] object. If the specified delay time in [delread~]/[delread4~] is longer than the size of the delay line or less than zero it is clipped to the length of the delay line., f 76
Note that in this help file we're using delay names with "\$0" (the patch ID number used to force locality in Pd)., f 40
Usually , [delread~]/[delread4~] must have the same block size , overlap and upsampling factors as the corresponding [delwrite~] object , otherwise you might get unexpected results , unless you really know what you're doing. This example patch uses the default block size of 64 samples but you can change it with:, f 63
<-- set all samples of delay line to zero.
[delread4~] ('vd' for 'variable delay'), f 21
In case [delwrite~] runs later in the DSP loop than the [delread~] or [delread4~] objects , the delay is constrained below by one vector length (usually 64 samples.) Open the file below as an example on how to control this to obtain very short delays., f 51
See also other examples in the "G" section for more fun with delays , such as feedback delays., f 46
Above we have the delay time ramping from one value to another during 1 second , which alters the pitch for this period., f 41
Important -->
see also:
set number of channels., f 12
<--
DSP on/off
<-- 3rd argument sets number of channels, f 21
This example shows how to set number of channels as the 3rd argument to [delwrite~] , so it can take a multichannel signal. You can also change the number of channels with the 'channels' message. A matching [delread~] or [delread4~] will simply take the existing number of channels., f 45
Using more signal inputs than the available number of channels is useful for implementing a multitap delay., f 46
The number of output channels in [delread4~] is the maximum of the number of input signals and the number of channels in [delwrite~]. If both are of the same size , each input signal sets the delay time of a correspondent delay channel. In case the numbers mismatch , the smaller wraps around until reaching the number of the bigger one (like [*~] and other math objects). So a single input value simply sets the delay time of all channels., f 46
mutichannel signal support ----------->, f 20
2nd argument: (initial) delay time in ms (default 0)
3rd argument: number of channels (default 1), f 47
updated for Pd version 0.56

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

msg „clear“
└─▶ delwrite~ \$0-delay 1000  (inlet 0: Signal)

msg „500“ #20
└─▶ delread~ \$0-delay 500  (inlet 0: Verzögerungszeit)
    └─▶ output~ #17  (inlet 0: Signal)

floatatom
└─▶ osc~ 440  (inlet 0: Frequenz)
    └─▶ delwrite~ \$0-delay 1000  (inlet 0: Signal)

msg „1000“ #32
└─▶ delread~ \$0-delay 500  (inlet 0: Verzögerungszeit)

msg „500“ #33
└─▶ pack f 1000  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ line~  (inlet 0: Zielwert)
        └─▶ delread4~ \$0-delay  (inlet 0: Verzögerungszeit (Signal))
            └─▶ output~ #7  (inlet 0: Signal)

msg „1000“ #34
└─▶ pack f 1000  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
```

## Objekte

- `delread4~` ×2
- `vd~` ×2
- `delread4~ \$0-delay`
- `delwrite~ \$0-delay 1000`
- `line~`
- `osc~ 440` ×2
- `output~` ×2
- `pack f 1000`
- `declare -stdpath ./`
- `clear`
- `delwrite~` ×2
- `delread~` ×2
- `500` ×2
- `fexpr~`
- `cnv 1 935 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `cnv 1 570 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `5 0 0 0 - - - 0`
- `1000` ×2
- `cnv 1 1 100 empty empty empty 8 12 0 13 #000000 #000000 0`
- `send~`
- `block~`
- `../3.audio.examples/G05.execution.order`
- `snapshot~` ×2
- `metro 250` ×2
- `loadbang` ×2
- `clone`
- `snake~`
- `channels 1`
- `channels 2`
- `\; pd dsp \$1`
- `set-dsp-tgl`
- `21 0 0 0 - - - 0`
- `snake~ in 2`
- `noise~`
- `delwrite~ cat 500 2`
- `40 0 0 0 - - - 0`
- `delread4~ cat`
- `sig~ 100 200 300 400`
- `delread~ cat 100`
- `delread~ \$0-delay 500`

