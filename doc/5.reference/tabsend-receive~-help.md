# tabsend-receive~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabsend-receive~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabsend-receive~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabsend-receive~-help.pd.txt#L1>

_124 Objekte · 39 Verbindungen · Tiefe 2 · 11 Canvas-Ebene(n)_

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

