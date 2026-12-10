# block~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/block~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/block~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/block~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 88 |
| Verbindungen | 16 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 6 |

## Beschreibung

see also:
INTERACTIONS BETWEEN BLOCK~/SWITCH~ AND OTHER OBJECTS IN PD
If using [send~] or [delwrite~] from a switched-off patch , the output of corresponding [receive~] and [delread~] objects in other running patches will cycle old input (and sound like garbage). [throw~] may be switched with impunity , but not [catch~]., f 69
The [dac~] and [adc~] don't work correctly if reblocked to a size other than 64! They also don't work if a parent window is reblocked and the window containing the [dac~] or [adc~] is reblocked back to the default block size and sample rate!, f 69
<-- switch this subpatch on and off
<-- creation arguments (if any) initialize blocking, f 40
<-- upsampled by factor of 2
<-- downsampled by factor of 2
<-- double overlap
<-- bigger block size
<-- block size 4096 , no overlap , no resampling
<-- measured time (msec) between blocks
DSP in this subwindow is turned on and off by the [switch~] object. Any subwindows of this window can also be switched off here. If a patch and a superpatch both have switches , both must be "on" for DSP to run in the patch., f 61
[switch~] takes optional arguments the same as [block~]. If you supply arguments to [switch~] , the patch will be switched AND reblocked., f 61
(args are blocksize , overlap , up/downsampling , DSP computation offset), f 40
<-- DSP computation offset by 1024 samples (which is the hop size of 4096 window and overlap of 4)., f 42
Note: DSP needs to be on
click to randomize the table at right, f 20
You can use the [switch~] object to single-step dsp in a subpatch. This might be useful for block operations that don't want to be synced to the sample clock: loading a window function in a table , or copying one table to another:, f 66
and the objects:
float -
NONE
bang -
1) float - set block size (default 64).
2) float - set overlap for FFT (default 1).
3) float - up/down-sampling factor (default 1).
- set block size , overlap and up/downsampling
[switch~]
- also switch subpatches if invoked as [switch~]
in the case of [switch~] , nonzero turns DSP on for the containing window , zero turns DSP off., f 53
in the case of [switch~] , when turned off , computes just one DSP cycle on the containing window., f 53
4) float - DSP computation offset in samples (default 0).
set <list> -
set argument values (size , overlap , up/downsampling , DSP computation offset)., f 53
[block~] and [switch~] -
set block size and on/off control for DSP, f 22
<= click
[block~] with window's default values
In addition , [switch~] allows you to switch DSP on and off for the owning patch window and all of its subwindows are also switched. (If a subwindow of a switched window is also switched , both switches must be on for the subwindow's audio DSP to run. Pd's global DSP must also be on.), f 68
A [switch~] or [block~] object without arguments does not reblock audio computation - in other words , block size and sample rate are as in the parent patch., f 68
[switch~] also takes a "bang" message that computes one block of DSP if it's switched off. This is useful for pre-computing waveforms , window functions or also for video processing., f 68
Pd's default block size is 64 samples. The [inlet~] and [outlet~] objects reblock signals to adjust for differences between parent and subpatch , but only power-of-two adjustments are possible. So for "normal" audio computations , all blocks should also be power-of-two in size. HOWEVER , if you have no [inlet~] or [outlet~] you may specify any other block size. This is intended for later use in video processing., f 68
<-- click and open example
<-- 'bang' lets you single-step DSP
<-- BUG! incompatibilities
to other objects, f 22
DSP on/off
args: block size , overlap , up-downsampling , offset
The [block~] and [switch~] objects set the block size , overlap , up/down-sampling ratio and DSP computation offset for the patch window. (The overlap and resampling ratio are relative to the super-patch.) You may have at most one [block~] or [switch~] object in any window., f 68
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

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `fft~`
- `bang~` ×2
- `t b b`
- `timer`
- `8 0 0 0 - - - 0`
- `tgl 19 0 empty empty empty 0 -6 0 8 #dfdfdf #000000 #000000 0 1`
- `set 4096 1 1`
- `set 4096 2 1`
- `set 8192 1 1`
- `set 4096 1 0.5`
- `set 4096 1 2`
- `bng 19 50 10 0 empty empty empty 0 -6 0 8 #dfdfdf #000000 #000000`
- `switch~ 4096 1 1 0`
- `set 4096 4 1 1024`
- `noise~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `tabwrite~ noise`
- `switch~ 4096`
- `cnv 19 254 138 empty empty empty 20 12 0 12 #ffffff #404040 0`
- `../3.audio.examples/G04.control.blocksize`
- `../3.audio.examples/J07.oversampling`
- `\; pd dsp \$1`
- `cnv 1 520 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `block~`
- `set-dsp-tgl`
- `block~ 64 1 1 0`

