# tabwrite~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 100 |
| Verbindungen | 30 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 9 |

## Beschreibung

creation argument initializes array name, f 22
stop recording
start recording
set destination array
start at index 500 (middle of this table), f 22
<= array with local name, f 13
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 27
NONE
bang -
stop -
stops recording into the array.
start <float> -
starts recording at given sample (default 0)., f 53
starts recording into the array (same as 'start 0')., f 53
set <list> -
1) list - sets table names to write to.
signal(s) -
signals with one or mode channels to write to arrays.
- write signals to arrays.
set the table names to write to. No argument unsets the object., f 34
<= click
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
see also:
DSP on/off
DSP on/off
[tabwrite~] works with multichannel signals if you give it more than one argument. Each channel is then written to a corresponding argument/table. The "set" message can also change the number of channels. Note that the arrays do not need to be of the same length., f 66
mutichannel signal support ----------->, f 20
[tabwrite~] records audio signals sequentially into one or more arrays. Sending it "bang" writes from beginning to end of the array. To avoid writing all the way to the end , you can send a "stop" message at an appropriate later time. The "start" message allows setting the array location at which the first sample is written. (Starting and stopping occur on block boundaries , typically multiples of 64 samples , in the input signal.), f 80
- write signals to arrays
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

msg „stop“
└─▶ tabwrite~ buffer  (inlet 0: Start-Bang)

msg „start 500“
└─▶ tabwrite~ buffer  (inlet 0: Start-Bang)

msg „set buffer“
└─▶ tabwrite~ buffer  (inlet 0: Start-Bang)

osc~ 200
└─▶ tabwrite~ buffer  (inlet 0: Start-Bang)

bng
└─▶ tabwrite~ buffer  (inlet 0: Start-Bang)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

msg „set“
└─▶ tabwrite~ buffer  (inlet 0: Start-Bang)
```

## Objekte

- `tabwrite~` ×3
- `tabread`
- `tabwrite`
- `tabsend~`
- `tabreceive~`
- `tabread4~`
- `stop`
- `start 500`
- `tabwrite~ buffer`
- `set buffer`
- `osc~ 200`
- `soundfiler`
- `set \$1`
- `symbol \$0-x`
- `array define \$0-x 10`
- `noise~`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×3
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 650 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `inlet`
- `pdcontrol`
- `dir`
- `pack s s`
- `loadbang`
- `\; pd open \$1 \$2`
- `makefilename %s/../2.control.examples`
- `15.array.pd`
- `16.more.arrays.pd`
- `\; pd dsp \$1` ×2
- `set-dsp-tgl` ×2
- `osc~ 1000`
- `osc~ 2000`
- `bng 20 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `set array11 array22`
- `set array22 array11`
- `tabwrite~ array11 array22`
- `metro 1000`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `cnv 19 198 138 empty empty empty 20 12 0 12 #e0e0e0 #404040 0` ×2
- `set array11`
- `snake~ in`
- `cnv 19 198 98 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `set`

