# pointer-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pointer-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pointer-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pointer-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 230 |
| Verbindungen | 78 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 12 |

## Beschreibung

see also:
sets to the "head" of the list
output current value
1) select a source
2) compare different pointers with source, f 20
you can also use template symbols, f 17
The "equal" message allows one to compare an incoming pointer with the stored pointer. On success , the pointer is sent to its corresponding outlet. On fail , a bang is sent through the rightmost outlet., f 71
<= click
send <symbol> -
bang - output the current value., f 61
vnext <float> -
delete -
delete the current object and output the next (or send a "bang" to the right outlet if it was the last one)., f 54
send-window <any> -
send any message to the canvas containing the scalar., f 54
equal <pointer> -
compare an incoming pointer with the stored pointer., f 54
pointer - store the pointer value (no output).
'n' number of outlets depend on creation arguments
1) list -
pointer - pointers of matching templates.
pointer - pointers for non matching templates.
send pointer to a receive name given by the symbol., f 54
traverse <symbol> -
template names. The number of templates creates 'n' corresponding outlets plus an extra outlet for non matching templates. If no argument is given , only one outlet is created besides rightmost., f 65
bang - when reaching the end of a list.
sets to the a canvas' "head" of the list , the symbol needs to be in the format 'pd-canvasname'., f 54
rewind -
move and output next pointer or "bang" to right outlet if we reach the end of the list. Optional "count" to specify number of items forward , "template" to filter for a specific template , and "selected" , nonzero to specify filtering for a selected item., f 54
short for "next 1 - <float>., f 54
[<field2> <value2>...
set <field> <value>
get <field> [field2...] -
get one or more field values. The result appears as a list out the rightmost outlet., f 54
goes back to the head of the list and output its pointer (only if pointer is currently set), f 54
[template] [selected] -
next [count]
- store the location of a scalar.
set value of one or more field., f 54
1) symbol - shared name between [vpointers]
2) list - as above for [pointer], f 41
move forward one item and output its pointer , or send a "bang" to the right outlet if we reach the end of the list., f 40
delete the current object and output the next one (or send a "bang" to right outlet if it was the last one in the list), f 42
Optional arguments to [pointer] allow you to select according to the template of the scalar being output:, f 37
reference or access scalar objects
The value of a [pointer] can be either a real scalar , or else the "head" (before the first element) of the list , which allows you to point to an empty list (for instance to append a scalar to the beginning of the list). Pointers are "safe": if you delete a scalar , pointers to it (and to any other scalar in the same window) are marked as invalid., f 86
testing pointer equality
set list1
change an array element, f 14
The "get" and "set" messages can get or set one or more values (numbers , symbols , or lists) into or out of a scalar. The arguments to "get" are the names of the fields desired , for instance "list1" in the examples below. (Note that the "traverse" and "next" messages are to set the pointer to the single scalar that is in this window)., f 67
You can get data out of array elements using a single "get" message by naming the field of the array ("array1" here below). The element number (\$1 , set by the radio button) and finally the field name of the array element ("list2")., f 64
set both 'x' and list1
Here are the templates. The object belongs to "template3" and has x , y , "list1" , and "array1" as fields. Array1 has elements whose template , "pointer-template3-element" , has x , y , and "list2" fields., f 71
To set one or more fields , send "set" with a field name and a value , which may be repeated as desired. To set a field within an array , name the array , the element number , and the field of the array element like the example below. (You can enter sub-arrays recursively too). If you set a text field the remaining arguments of the message become the new text (so that should be the last thing you set in this message)., f 56
go back to the head of the list containing current pointer, f 31
test equality of two pointers
more on "next"
start and get next scalar (outputs first in window if any), f 32
"next 2" to go forward 2 scalars
"next 2 template1" to go forward to second scalar whose template is template1, f 43
third argument nonzero to search for a selected element. (The window must be visible for this to work). Here , the template "-" means "match any template"., f 40
"next" is equivalent to "next 1 - 0".
"vnext" is short for "next 1 -" , a nonzero argument means search for next selected object., f 32
get fields of a scalar
set them
more on "set" and "get"
templates used in this example:, f 16
find and output the scalar nearest to (x , y), f 26
send a message to the containing canvas
[pointer] manages a reference to a scalar object (as defined by a [struct] object). The right inlet takes a pointer and stores it. A bang outputs it , and a pointer to the main inlet does both. "set" and "get" messages allow accessing or modifying the scalar. "traverse" , "next" , and "nearest" allow initializing the reference or moving it from scalar to scalar within a window., f 86
A [vpointer] is like [pointer] , with an added first argument that names them - [vpointer] objects that share a name refer to the same pointer., f 36
testing pointer validity
If invoked as 'vpointer' , an unset pointer object responds to messages such as "bang" , "next" , etc. , by sending a bang to its leftmost object , same as if the end of list is reached. This is better behavior than that of the original "pointer" object which prints an error message in that case. The original object is left as it was for back compatibility., f 72
stupid old behavior
better behavior
"vpointer" , like "value" , can assign a pointer to a name by which you can refer to it later. For example , these two message boxes set the vpointer "global-pointer-name" to either the tfirst or second object in the "pointer-data" window:, f 66
another way to set a vpointer is simply to send it , by name , a pointer as a message.
(This might be a useful way to initialize a vpointer when a patch is created , since the "struct" object then gives you a "new" notification. You can select according to whatever field you wish and send the pointer onward to an appropriately named "vpointer".)
once the "vpointer" is set you can use it the same way as a "pointer" , for instance to get or set field values like this:
<-- set vpointer to first item
<-- set vpointer to second item, f 16
using named vpointers
updated for Pd version 0.57
send pointer to a receive name:, f 18
send name of containing canvas to right outlet
output of "get" message or bang on empty pointer or end-of-list, f 33

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „traverse pd-pointer-data“ #12
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)
    └─▶ print out2  (inlet 0: beliebige Nachricht)

msg „next“ #13
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „next“ #16
└─▶ pointer template1 template2  (inlet 0: Zeiger)
    ├─▶ print template1  (inlet 0: beliebige Nachricht)
    ├─▶ print template2  (inlet 0: beliebige Nachricht)
    ├─▶ print other  (inlet 0: beliebige Nachricht)
    └─▶ print bangout  (inlet 0: beliebige Nachricht)

msg „traverse pd-pointer-data“ #17
└─▶ pointer template1 template2  (inlet 0: Zeiger)
    ├─▶ print template1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print template2  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ print other  (inlet 0: beliebige Nachricht)  … bereits oben
    └─▶ print bangout  (inlet 0: beliebige Nachricht)  … bereits oben

msg „send pointer-help“
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

r pointer-help
└─▶ print pointer-help  (inlet 0: beliebige Nachricht)

tgl
└─▶ msg „send-window vis \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ pointer, f 12  (inlet 0: Zeiger)
        ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
        ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
        └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „delete“
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

bng #39
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „rewind“
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „nearest 40 50“
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „equal“
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

msg „get x y“
└─▶ pointer, f 12  (inlet 0: Zeiger)
    ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben

floatatom [20–300]
└─▶ msg „set x \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ pointer, f 12  (inlet 0: Zeiger)
        ├─▶ print out1  (inlet 0: beliebige Nachricht)  … bereits oben
        ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
        └─▶ print out2  (inlet 0: beliebige Nachricht)  … bereits oben
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

## Objekte

- `pointer` ×12
- `filledpolygon z 0 1 0 0 20 0 20 30 0 30`
- `struct template1 float x float y float z`
- `filledcurve 909 0 0 0 0 30 30 60 0 30 -30 0 0`
- `struct template2 float x float y`
- `get`
- `set`
- `append`
- `getsize`
- `setsize`
- `element`
- `pointer, f 12`
- `traverse pd-pointer-data` ×2
- `next` ×7
- `print out1`
- `print out2`
- `print template1`
- `print template2`
- `print other`
- `print bangout`
- `send pointer-help`
- `r pointer-help`
- `print pointer-help`
- `send-window vis \$1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `delete`
- `traverse pd-pointer-data \, bang` ×2
- `equal \$1`
- `pointer template1 template2` ×2
- `print equal`
- `print not-equal`
- `loadbang`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `cnv 5 595 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 595 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 595 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 595 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 595 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 595 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 595 1 empty empty 'n': 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 595 1 empty empty 'n'+1: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 595 1 empty empty rightmost: 8 12 0 13 #7c7c7c #000000 0`
- `vpointer` ×3
- `cnv 1 595 1 empty empty for\ [pointer] 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 595 1 empty empty for\ [vpointer] 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 900 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `rewind`
- `vpointer pointer-name`
- `nearest 40 50`
- `filledpolygon 900 0 1 0 0 20 0 20 30 0 30`
- `drawtext list1 25 0 0 list1=`
- `\; pd-set_and_get scalar pointer-template3 50 50 \\\;`
- `plot array1 0 1 25 20`
- `struct pointer-template3 float x float y float z array array1 pointer-template3-element list list1`
- `struct pointer-template3-element float x float y list list2`
- `drawtext list2 25 0 0 list2=`
- `traverse pd-set_and_get \, next \, get list1, f 30`
- `17 0 0 0 - - - 0`
- `16 0 0 0 - - - 0`
- `hradio 20 1 0 3 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0`
- `traverse pd-set_and_get \, next \, get array1 \$1 list2`
- `traverse pd-set_and_get \, next \, set list1 1 \$1 3 four five, f 30`
- `5 0 0 0 - - - 0` ×6
- `5 20 500 0 - - - 0`
- `20 0 0 0 - - - 0` ×2
- `traverse pd-set_and_get \, next \, get x y list1, f 30`
- `5 -20 80 0 - - - 0`
- `traverse pd-set_and_get \, next \, set array1 1 y \$1, f 30`
- `traverse pd-set_and_get \, next \, set x \$1 list1 x is \$1, f 30`
- `equal`
- `traverse pd-pointer-data \, next` ×3
- `pointer template1 template2, f 57`
- `get template1 x y z, f 13`
- `traverse pd-pointer-data \, next 2`
- `traverse pd-pointer-data \, next 2 template1, f 25`
- `get template2 x y, f 13`
- `bng 20 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000` ×6
- `traverse pd-pointer-data \, next 1 - 1, f 25`
- `traverse pd-pointer-data \, vnext 1`
- `struct`

_… 8 weitere Objekt-Typen (siehe Rohtext/txt)_

