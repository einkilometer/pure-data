# adc~_dac~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/adc~_dac~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/adc~_dac~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/adc~_dac~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 87 |
| Verbindungen | 20 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

(input from channel 5 only)
(output to channels 1 , 2 , 5 , and 23)
<= click
('n' outlets depends on creation arguments)
- audio input from sound card.
NONE
('n' inlets depending on creation arguments)
- audio output to sound card.
-m <list>:
set <list> -
resets arguments to new values , either as independent channels or multichannel setting from the -m flag.
set <list> - resets arguments to new values as independent channels., f 68
signals -
a multichannel output if invoked with the -m flag.
1) list -
set output channels (default: 1 2).
signal(s) -
1) list - set mono input channels (default: 1 2).
signal - signal from the given channel input.
creates a multichannel signal with number of input channels and starting channel (default 2 1)., f 54
signal to given output channel. For multichannel signals , the first channel is sent to the given output channel and the rest to the following ones.
- Audio Input from sound card
- Audio Output to sound card
Real-time audio input and output for Pd is provided by [adc~] and [dac~] , respectively. "adc" stands for "Analog to Digital Converter" and "dac" stands for "Digital to Analog Converter". This gives the idea that inputs and outputs are only analog signals , but that's misleading as you can also have digital inputs and outputs (it all depends on your soundcard configuration). By default these objects are stereo (with channel numbers 1 , 2) but you can specify different channel numbers via arguments as in:, f 68
The number of channels Pd inputs and outputs also depends on your soundcard. The soundcard and number of ins/outs are set on Pd's command line or in the "audio settings" dialog. You can open patches that want more channels out of range , these will be dropped in [dac~] or output zero in [adc~]., f 64
If more than one [dac~] outputs to the same channel , the signals are added. Duplicate [adc~] objects output duplicate signals.
updated for Pd version 0.54
DSP on/off
The [*~] object also supports multichannel signals. Use the slider to control the output volume., f 29
volume
The [dac~] object distributes the channels to the existing outputs starting at the number given by its argument. In the example below we have a stereo signal that gets distributed from output 1!, f 52
In [adc~] the '-m' flag creates a multichannel output. Optional arguments are number of channels (default 2) and starting channel (default 1). So below with the default settings we have a stereo signal with no offset and we get channels 1 and 2 in the multichannel output., f 55
Below , [adc~ -m 3 5] outputs a three-channel signal that consists of input channels five , six and seven! Note that in this case the "set" message sets the number of channels and starting channel number , as in the creation arguments., f 58
<-- 2 channels (1 , 2)
<-- 3 channels (5 , 6 , 7)
There is no corresponding "-m" flag since [dac~] infers its channel counts from the signals connected to it. Hence , the "set" message can only reset the starting channel independently for all the inlets.
The [adc~] and [dac~] objects support multichannel signals , see --->, f 37
The "set" message to either [dac~] or [adc~] resets the independent channel(s)., f 28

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

msg „set 5“
├─▶ dac~ 1  (inlet 0: linkes Signal)
└─▶ adc~ 1  (inlet 0)
```

## Objekte

- `adc~ 5`
- `dac~ 1 2 5 23`
- `dac~ 1` ×2
- `set 5`
- `adc~ 1`
- `adc~` ×2
- `dac~` ×2
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 1 550 1 empty empty 'n': 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty arguments: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 515 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `osc~ 440`
- `osc~ 660`
- `*~`
- `hsl 162 19 0 1 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `pow 4`
- `\$1 10`
- `line~`
- `\; pd dsp \$1`
- `set-dsp-tgl`
- `snake~ out`
- `env~` ×2
- `5 0 0 0 - - - 0` ×2
- `adc~ -m 3 5`
- `set 2 1`
- `set 3 5`
- `adc~ -m`
- `set 2`
- `snake~ in 2`
- `set 1`

