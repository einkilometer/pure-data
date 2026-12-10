# bag-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bag-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bag-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bag-help.pd.txt#L1>

_180 Objekte · 112 Verbindungen · Tiefe 2 · 6 Canvas-Ebene(n)_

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

bng
└─▶ bag #14  (inlet 0: Wert)

msg „60 127“
└─▶ listbox  (inlet 0: Liste)

msg „62 127“
└─▶ listbox  (inlet 0: Liste)

msg „clear“
└─▶ bag #14  (inlet 0: Wert)

msg „flush“
└─▶ bag #14  (inlet 0: Wert)

msg „count 60“
└─▶ bag #14  (inlet 0: Wert)

tgl
└─▶ msg „unique \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ bag #14  (inlet 0: Wert)
```

