# tabsend-receive~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabsend-receive~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabsend-receive~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabsend-receive~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 124 |
| Verbindungen | 39 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 11 |

## Beschreibung

updated for Pd version 0.43
creation argument: initializes table name, f 22
use 'set' message to change table's name, f 20
creation argument: initializes table name, f 23
'set' message to change table name, f 17
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 21
NONE
1) symbol -
- write a block of audio to arrays continuously.
- read a block of audio from arrays continuously.
set <list> - set table names.
signal(s) - 1 or more channels to write to corresponding arrays., f 64
1) list - set table names (default: empty symbol).
set <list> - set table names.
set table names (default: empty symbol).
signal(s) - outputs 1 or more channels from matching arrays.
<= click
see also:
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
Use [tabsend~]/[tabreceive~] to write a block of audio to and receive it from an array. By default a block is 64 samples but this can be changed with the [block~] object.
<-- example with a different block size, f 20
arrays can also be defined with the array object., f 27
this subpatch runs with a block size of 1024 samples., f 27
<- click
<-
Like pairs of [send~]/[receive~] and delay lines , [tabsend~] and [tabreceive~] work with any block sizes. The default block size is 64 but you can change it with the [block~] object.
DSP on/off
DSP on/off
[tabsend~] and [tabreceive~] have support for multichannel signals in a similar fashion to the way [tabwrite~] and [tabplay~] work. This way , [tabsend~] takes multichannel signals and distributes it to arrays and [tabreceive~] generates multichannel signals if it has more than one table argument. The set message also replaces all table names., f 71
mutichannel signal support ----------->, f 20
- read a block of audio from arrays continuously
- write a block of audio to arrays continuously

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

osc~ 440
└─▶ tabsend~ table-1  (inlet 0: Signal)

msg „set table-1“ #4
└─▶ tabsend~ table-1  (inlet 0: Signal)

msg „set table-2“ #6
└─▶ tabsend~ table-1  (inlet 0: Signal)

msg „set table-1“ #15
└─▶ tabreceive~ table-1  (inlet 0)
    └─▶ print~  (inlet 0: Signal)

msg „set table-2“ #16
└─▶ tabreceive~ table-1  (inlet 0)

bng
└─▶ print~  (inlet 0: Signal)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `tabsend~` ×3
- `osc~ 440`
- `set table-1` ×2
- `tabsend~ table-1`
- `set table-2` ×2
- `block~`
- `send~`
- `array`
- `tabreceive~` ×3
- `tabreceive~ table-1`
- `print~` ×3
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×4
- `tabwrite~`
- `set \$1`
- `symbol \$0-x`
- `array define \$0-x 64`
- `noise~` ×2
- `cnv 1 700 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `inlet`
- `pdcontrol`
- `dir`
- `pack s s`
- `loadbang`
- `\; pd open \$1 \$2`
- `makefilename %s/../2.control.examples`
- `15.array.pd`
- `16.more.arrays.pd`
- `throw~`
- `block~ 1024`
- `array define \$0-buffer 1024`
- `tabsend~ \$0-buffer`
- `tabreceive~ \$0-buffer`
- `\; pd dsp \$1` ×2
- `set-dsp-tgl` ×2
- `snake~ in`
- `snake~ out`
- `osc~ 500`
- `osc~ 1000`
- `print~ L`
- `print~ R`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `tabsend~ array55 array66`
- `set array55 array66` ×2
- `set array66 array55` ×2
- `tabreceive~ array55 array66`
- `cnv 19 198 138 empty empty empty 20 12 0 12 #e0e0e0 #404040 0` ×2
- `cnv 19 198 98 empty empty empty 20 12 0 12 #e0e0e0 #404040 0` ×2

