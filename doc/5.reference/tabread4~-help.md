# tabread4~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 171 |
| Verbindungen | 83 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 12 |

## Beschreibung

- 4-point-interpolating table lookup for signals
<= array with local name, f 13
You can also load '\$0' in a float object and send it to a message that works like a send to send messages to an array., f 40
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
- 4-point-interpolating table lookup for signals.
sets table onset., f 42
signal(s) -
value(s) of index input from given table(s).
1) list - sets table names to read from.
signal -
set <list> -
set the table names. No argument unsets the object. Setting the table names also sets the number of channels., f 57
signal(s) -
sets index(es) for table(s) with interpolation.
<= click
Open this example for more details on setting onset:, f 35
see also:
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
DSP on/off
The number of channels in [tabread4~] depends on the maximum of input channels and given tables. If both are of the same size , each input signal corresponds to an index of a given table. In case the numbers mismatch , the smaller wraps around until reaching the number of the bigger one (like [*~] and other math objects). This is especially useful when you have a single input to read from many tables or use a single table as a waveshaper for multichannel inputs. The "set" message resets the table names and can change the number of signals in the output. Note that the arrays do not need to be of the same length and that you can repeat array names., f 72
set table onset to improve the accuracy of indexing (useful if you have Pd compiled for single precision), f 31
"set" message lets you switch between arrays, f 22
onset ->
[tabread4~] is used to build samplers with more flexibility than [tabplay~] and other table lookup algorithms. The interpolation scheme is 4-point polynomial as used in [delread4~] and [tabosc4~]., f 67
Reading frequency -->, f 13
size and duration <-- in ms, f 9
To build a playing sampler with [tabread4~] we need to load a file into an array with [soundfiler] and get its size in samples and sample rate. Two looping samplers are provided here implemented with [phasor~] and [line~] , both of which can play the sample with different speeds., f 43
speed (%)
speed (%)
restart
The [phasor~] method is always looping and can easily switch to play backwards with negative speeds. Resetting the phase to '0' restartsl, f 31
The [line~] can be triggered with bangs to play once or keep looping with a [metro]., f 29
Check the 3.audio.examples series for more advanced sampler algorithms., f 37
open to see how to deal with '\$0', f 17
-->
open for player --> examples, f 10
The incoming signal is the index , which is clipped to and must be in the range from 1 to (size-2) so that the 4-point interpolation is meaningful (from 1 to 8 in this example)., f 56
mutichannel signal support -------->, f 18
no argument unsets the object, f 30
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

floatatom [0–10]
└─▶ sig~ #39  (inlet 0: Zahl)
    └─▶ tabread4~ table2-ex  (inlet 1: Array-Name (Nachricht))
        └─▶ snapshot~  (inlet 0: Signal)
            └─▶ floatatom  (inlet 0: Wert)

msg „set table2-ex“
└─▶ tabread4~ table2-ex  (inlet 0: Index (Signal))

hsl
└─▶ floatatom [1–8]  (inlet 0: Wert)
    └─▶ sig~ #1  (inlet 0: Zahl)
        └─▶ tabread4~ table2-ex  (inlet 0: Index (Signal))

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

loadbang
└─▶ metro 200  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ s bang  (inlet 0: Nachricht)

r bang
└─▶ snapshot~  (inlet 0: Signal)

msg „set“
└─▶ tabread4~ table2-ex  (inlet 0: Index (Signal))
```

## Objekte

- `snapshot~` ×3
- `sig~` ×2
- `6 1 8 0 - - - 0` ×2
- `6 0 0 0 - - - 0` ×2
- `tabread4~` ×3
- `tabwrite~`
- `tabsend~`
- `tabreceive~`
- `tabplay~`
- `5 0 10 0 - - - 0`
- `../3.audio.examples/B15.tabread4~-onset`
- `tabosc4~`
- `soundfiler` ×2
- `loadbang` ×6
- `\; table2-ex resize 10 \; table2-ex bounds 0 10 10 0 \; table2-ex xlabel -0.2 0 1 2 3 4 5 6 7 8 9 \; table2-ex ylabel -0.3 0 1 2 3 4 5 6 7 8 9 10 \; table2-ex 0 1 4 2 8 5 6 1 7 4 2`
- `tabread4~ table2-ex`
- `set table2-ex`
- `f \$0`
- `set \$1`
- `symbol \$0-x`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `array define \$0-x 10`
- `\; \$1-x 0 1 0 -1 0 1 0 -1 1 0 -1`
- `metro 200` ×2
- `hsl 162 19 1 8 0 0 empty empty empty -2 -8 0 10 #dfdfdf #000000 #000000 0 1`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 830 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `inlet`
- `pdcontrol`
- `dir`
- `pack s s`
- `\; pd open \$1 \$2`
- `makefilename %s/../2.control.examples`
- `15.array.pd`
- `16.more.arrays.pd`
- `\; pd dsp \$1`
- `set-dsp-tgl`
- `6 0 10 0 - - - 0` ×2
- `r bang` ×2
- `set array100 array99`
- `tabread4~ array99 array100`
- `cnv 19 198 98 empty empty empty 20 12 0 12 #e0e0e0 #404040 0` ×2
- `18 0 0 0 - - - 0`
- `set array99`
- `sig~ 0 0`
- `set array99 array100 array99`
- `s bang`
- `cnv 19 248 198 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `7 0 0 0 - - - 12`
- `16 0 0 0 - - - 0` ×2
- `cnv 19 248 98 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `read -resize ../sound/bell.aiff tabread4`
- `\$1`
- `s size`
- `s fileSR`
- `r size` ×3
- `r fileSR` ×2
- `swap`
- `9 0 0 0 - - - 0`
- `/` ×2
- `phasor~`
- `tabread4~ tabread4` ×2
- `output~` ×2
- `*~ 1`
- `*~`
- `0`
- `7 -200 200 0 - - - 0`
- `/ 100` ×2
- `* 1000`
- `t f f`
- `metro`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `0 \, \$1 \$2`
- `line~`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`

_… 7 weitere Objekt-Typen (siehe .pd.txt)_

