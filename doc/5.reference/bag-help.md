# bag-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bag-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bag-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bag-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 180 |
| Verbindungen | 112 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 6 |

## Beschreibung

Output is in the printout window., f 17
see also:
float -
- collection of numbers
flush -
clear -
clear stored values from the bag (no output)., f 47
output stored values and clear the bag., f 47
value to store or delete depending on the flag.
bang -
float - the stored values on bang or flush message.
unique <float> -
output stored values but don't clear them., f 47
set <1> or clear <0> "unique" flag., f 47
float - store flag: true (nonzero) or false (zero)., f 57
count <float> -
count the number of stored values that correspond to the given float (output is on the 2nd outlet)., f 49
float -
output count value on "count" message.
bang -
reports duplicate in "unique" mode.
'-u': flag to prevent multiple copies of same value.
none, f 7
<= click
<-- add or delete elements
- collection of numbers
output
<-- clear
<-- clear and output
The first inlet is a number to add or delete. If the second inlet is nonzero , the number is added to the collection , otherwise it is removed. A list can also be given , which distributes the values into the inlets as usual in Pd., f 69
By default , the collection may have many copies of the same number , but if set to unique mode (via the "unique" message or "-u" flag) , duplicates are dropped and a "bang" is sent out the second outlet., f 69
You can output the collection with a bang , output and empty it with a "flush" message , or just empty it with "clear"., f 69
set or clear "unique" flag. A bang is set to the right outlet when there's a repeated input., f 31
The [bag] object maintains a variable-length collection of numbers , for instance to implement a MIDI-style sustain pedal or an arpeggiator., f 69
Sustain
send a repeated note, f 8
generate random notes, f 12
<--
use [stripnote] to filter note offs , which are flushed when the sustain toggle is set to off., f 15
This is a way to implement a sustain pedal. The unique flag is set here by default to manage repeated notes , where it sends a note off before repeating the note. If you set it to "unique 0" , then the note offs are stacked and all of them are sent when the sustain pedal is turned off., f 39
stack note offs
retrigger by sending a note off before repeating the note, f 20
play and hold a chord
release it
BPM
mul
Below we have a way to sequence through notes stored in a [text] object with a [metro] object. The notes are stored to the right with the help of [bag]., f 40
down
up
Above , we clear the [text] contents every time we play a new note and use [bag] to output all of its contents with a bang message. Then the contents of the sequence are sorted and the size of the sequence is queried to use as the module of the sequence counter., f 46
ms
duration
relative duration
<-- emulate note on/off messages, f 20
This example shows how to use [bag] to tell us the number of active voices in it., f 43
Number of currently on voices
updated for Pd version 0.56
Examples:
<-- query how many 60s are in the collection (the count is sent to the second output), f 30

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „60 0“
└─▶ listbox  (inlet 0: Liste)
    └─▶ bag #14  (inlet 0: Wert)
        ├─▶ print bag  (inlet 0: beliebige Nachricht)
        └─▶ print bag-outlet2  (inlet 0: beliebige Nachricht)

msg „62 0“
└─▶ listbox  (inlet 0: Liste)
    └─▶ bag #14  (inlet 0: Wert)  … bereits oben

bng
└─▶ bag #14  (inlet 0: Wert)
    ├─▶ print bag  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print bag-outlet2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „60 127“
└─▶ listbox  (inlet 0: Liste)
    └─▶ bag #14  (inlet 0: Wert)  … bereits oben

msg „62 127“
└─▶ listbox  (inlet 0: Liste)
    └─▶ bag #14  (inlet 0: Wert)  … bereits oben

msg „clear“
└─▶ bag #14  (inlet 0: Wert)
    ├─▶ print bag  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print bag-outlet2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „flush“
└─▶ bag #14  (inlet 0: Wert)
    ├─▶ print bag  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print bag-outlet2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „count 60“
└─▶ bag #14  (inlet 0: Wert)
    ├─▶ print bag  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print bag-outlet2  (inlet 0: beliebige Nachricht)  … bereits oben

tgl
└─▶ msg „unique \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ bag #14  (inlet 0: Wert)
        ├─▶ print bag  (inlet 0: beliebige Nachricht)  … bereits oben
        └─▶ print bag-outlet2  (inlet 0: beliebige Nachricht)  … bereits oben
```

## Objekte

- `60 0`
- `62 0`
- `print bag`
- `makenote`
- `bag` ×4
- `poly`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0` ×2
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 535 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `print bag-outlet2`
- `bng 20 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `7 0 0 0 - - - 0` ×2
- `60 127`
- `62 127`
- `clear` ×2
- `flush` ×2
- `count 60`
- `unique \$1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 64` ×5
- `stripnote`
- `route 0 1`
- `sel 0`
- `pack`
- `f` ×2
- `t l l f`
- `\$1 0`
- `list prepend 0`
- `pack f f`
- `tgl 23 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `loadbang` ×2
- `bag -u` ×2
- `makenote 127 250`
- `60`
- `5 0 0 0 - - - 0` ×4
- `+ 60`
- `random 12`
- `bng 21 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `10 0 0 0 - - - 0` ×2
- `unique 0`
- `unique 1`
- `print Sustain`
- `text define notes`
- `t b b l b`
- `text insert notes`
- `sort`
- `text get notes`
- `text size notes`
- `mod`
- `+ 1` ×2
- `> 0`
- `change`
- `tgl 19 0 empty metro empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `line~`
- `\$1 10`
- `mtof`
- `*~`
- `tempo \$1 permin`
- `5 0 0 0 - bpm - 0`
- `expr 1/$f1`
- `4 0 0 0 - mul - 0`
- `metro`
- `expr 60000/$f1`
- `*` ×2
- `t b f` ×2
- `hsl 162 19 0.25 1 0 0 empty dur empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `makenote 1`
- `output~`
- `tabosc4~ wave, f 8`
- `route float`
- `40 127 \, 45 127 \, 49 127 \, 52 127`
- `40 0 \, 45 0 \, 49 0 \, 52 0`
- `array define wave 2051`
- `\; bpm 120 \; mul 4 \; dur 0.75 \; wave sinesum 2048 1 0.5 0.33333 0.25 0.2 0.166667 \, normalize, f 26`
- `3 0 0 0 - - - 0`

_… 12 weitere Objekt-Typen (siehe Rohtext/txt)_

