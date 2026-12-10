# list-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/list-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/list-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/list-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 652 |
| Verbindungen | 222 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 27 |

## Beschreibung

good
bad
ugly
these two are equivalent:, f 13
Messages in Pd are somewhat artificially divided into two classes. First are data-holding messages (bang , float , symbol , list and pointer) which are the primary way of communicating between objects. Second is "everything else" (you could call them out-of-band messages , metamessages or generic messages) , which are provided for specific functionalities in complex objects and describe changes in configuration , read and write files , quit Pd , etc. It's not clear whether this was a good design choice , but it's entrenched., f 69
The distinction becomes visible , and ugly , when the leading item in a data-holding message is a symbol. In this case , to disambiguate it from the other sort , the message has a selector , "list" or "symbol" prepended to it. Underneath , there is always a selector in front of data messages , but it is implied if the first data item is a number (a 'float' selector is implied for a single number and a 'list' selector is implied for lists that start with a number)., f 69
In the example below , the top message sets \$1 to "x.wav" and \$2 to 48000 in the "read" message. The lower message box outputs the message "read x.wav 48000". The "set" message changes the content of the message box itself (click on the longer message box below to repair the damage.) The "ugly" message is neither "list" nor "set" but a 'x.wav' message , so the first element of the message is 48000 and there's no second element , this is why it's "ugly" and an error is given that the '\$2' argument is out of range (which becomes 0). A bang is the same as an empty list so both '\$1' and '\$2' are out of range., f 69
uglier
for more details on \$1 variables , check the help file of message boxes:, f 33
Conceptually , a float and a symbol are 1 element lists. Conversely , a list with one element is converted to a float or symbol. Similarly a bang is a zero element list and an empty list becomes a bang. You can find this behaviour throughout the functions of [list]. You can also see it in the help file of [route] and how it handles selectors., f 69
- append the second list to the first
- prepend the second list to the first
- split a list in two
- trim the "list" selector off
<= click
NONE.
anything -
list -
list messages to be trimmed.
symbol -
the symbol selector is also trimmed.
any other messages are output intact.
anything -
trimmed list.
- remove list selector.
- remove list selector.
list selector gets trimmed
implicit list selector remains implicitly
don't get altered:
Symbol messages get the symbol selector trimmed:, f 20
The [list trim] object trims the 'list' selector of lists. If the input is not a list , then the output is unaltered. A symbol is considered a one element list and its selector is also trimmed. Lists that start with floats have an implicit list selector that does not get trimmed., f 61
same for right inlet...
<= click
- append a second list to the first
1) list - initialize the list to append (default empty).
list - the concatenated list.
anything -
set messages to concatenate to a second list and output (a bang is a zero element list)., f 49
anything -
set messages to append to the first list (a bang is a zero element list and clears it)., f 49
- append a second list to the first
a non-list message is converted to a list
a number is one-element list
Use [list append] to concatenate a second list (defined via arguments or the right inlet) to the first list via the left inlet., f 74
a "bang" is the same as a zero-element list , so it outputs the list stored as an argument or via the right inlet
as a zero-element list , a bang clears the second list, f 30
<-- creation args initialize the list to append
numeric list (a number as the first item makes this a list)
a symbol is also a one-element list
list starting with symbol (needs explicit "list" selector)
one-element lists
-
defaults to [list append] , in which case it can take lists that start with a number as arguments (symbols are expected to be a function)., f 69
list with three symbols
... etc
<= click
anything -
messages to be split into smaller lists.
float - sets new 'n' split point.
list - the remaining portion of the list.
list - the first 'n' elements of the list.
list - if incoming list is shorter than n.
- cut a list into smaller ones.
1) float - initialize split point (default 0).
- cut a list into smaller ones
number , it's a list., f 22
<-- if the first item is a
<-- creation arg inits split point 'n'
new split point 'n'
first 'n' elements of the list
input list if shorter than 'n', f 16
The [list split] object takes lists and outputs the first 'n' items (left outlet) and the remaining ones (middle outlet). If the incoming list also has 'n' items , the middle outlet spits a bang (the same as a list with zero elements). The two outputs appear in the usual right-to-left order., f 75
non-list messages are converted to lists
the rest of the list (or bang if input list's length = n), f 29
a bang is a zero element list (goes out the right outlet if n > 0), f 35
floats/symbols are one element lists
In case there are fewer than 'n' items in the list , it is output (in its entirety) via the third outlet instead. The creation argument or the inlet sets the 'n' split point. Lowest split point 'n' is zero , in which case a bang (zero element list) comes out the left outlet and the input list comes out via the mid outlet., f 75
<= click
1) list - initialize the list to append (default empty).
anything -
anything -
- prepend a second list to the first
set messages to be prepended by a second list and output (a bang is a zero element list)., f 49
list - the prepended list.
set messages to prepend to the first list (a bang is a zero element list and clears it)., f 49
- prepend a second list to the first
Use [list prepend] to prepend a second list (defined via arguments or the right inlet) to the first list via the left inlet., f 74
<-- creation args initialize the list to prepend
same for right inlet...
a non-list message is converted to a list
a number is one-element list
a "bang" is the same as a zero-element list , so it outputs the list stored as an argument or via the right inlet
as a zero-element list , a bang clears the second list, f 30
numeric list (a number as the first item makes this a list)
a symbol is also a one-element list
list starting with symbol (needs explicit "list" selector)
one-element lists
send
-- add --
example 1: simple rhythmic sequencer
The bottom part of the patch takes numbers off the beginning of the list , one by one , to use as delays., f 52
printout shows the sequence as it starts.
The rest of the list is stored for next time.
Split off the first item. If there is none , nothing comes out the first or second outlet , but instead we get a "bang" from the third one., f 47
After delay , output a bang and recall the rest of the list.
<= test message
The top part of this patch builds up a message from a variable number of elements provided sequentially., f 52
clear stored list
[list store] stores the growing message which is output by the "send" button., f 28
simple sequencer
clear
send
example 2: sequencer with pitch
-- add --
This example is a modification of example 1 showing how to build up lists with more than one item per iteration. We regard pairs of numbers as specifying a delay time and a pitch. Unlike the previous example , the delay here is interpreted as the delay until the next event , not the delay since the previous one. This is done by taking the "pitch" output before the delay object (previously the "output" was taken from the delay object's output). We also build the list in a different way., f 72
The [list prepend] object stores the list and , each time a number arrives , prepends the previous list to it. [trigger list] is needed only to connect outlet of [list prepend] to its own inlet., f 52
another sequencer
First store list , then start the loop
Store the remaining list.
<= click to test
example 3: iterating a message without delays
The [until] object can be used as shown to iterate through all the items of a list., f 43
[until] bangs its output until told to stop by a "bang" to its right inlet., f 38
- output number of items in list
<= click
NONE.
anything -
messages to have its elements counted.
- number of items in list
float - list's length.
- number of items in list
The [list length] object outputs the number of elements in a list or another message., f 61
a bang is a zero element list
(hence the output is 0)
- build up or break down a list
set item 1 to value 5
insert 'foo' and 'bar' before item 1
delete all list items , starting at index 2
delete 3 items , starting at index 1
delete item at index 1
set items , starting at index 1 , to 5 6 7 (superfluous items are ignored.), f 40
send the stored list to a named receiver
<-- click
Dealing with "\$0": for abstractions with local receive names , load the "\$0" in something like a symbol object as they don't work in messages, f 47
prepend a list to the stored list
append a list to the stored list
output list
These methods manipulate the store list but do not force an output , you need a bang afterwards:, f 48
zero-element list clears stored list
<= click
anything -
- put together or break apart a list to/from sublists
1) list - initialize the stored list (default empty).
list -
concatenate incoming list with stored list and output (a bang is a zero element list and outputs stored list)., f 59
prepend <list> - prepend a list to the stored list., f 76
append <list> - append a list to the stored list., f 75
set stored list (a bang is a zero element list and clears it)., f 50
get <list> -
output an item (if only one float is given) or sublist , where first element sets staring index and the second sets ending index (-1 is end of the list)., f 59
set <list> -
set values starting at index from the first element., f 59
insert <list> -
insert values before index from the first element., f 59
delete <list> -
delete a given item for just one float or a number of items specified in the second element starting at index from the first element (-1 means delete all items from given index).
send <symbol> - send stored list to a named receiver., f 75
bang - when get message fails.
list -
the stored list at bangs , the concatenated list at list input or sublists via 'get' message.
- put together or break apart a list to/from sublists
numeric list
lists concatenate incoming list with stored list (list starting with symbol needs an explicit "list" selector).
right inlet can take non-list messages and sets stored list
a number is one-element list
<-- creation args initialize the list to append
a symbol is also a one-element list
1 element lists
bang if "get" message fails with elements out of range
output item at index 1 (counting from zero)
'-1' is up to the end of the list , so output all list items starting at index 2, f 79
output a sublist (starting at index 1 , of length 3). If the index is out of range or there are not enough items available , a "bang" is sent to right outlet., f 80
a bang is zero-element list and just outputs the stored list
set stored list:
<-- more methods (set , insert , delete , prepend , append and send), f 65
list iterator
<= click
symbol -
Open specific references in each subpatch detailing each function on parent patch., f 41
- building and using variable-length messages
sets the function of [list] , possible values: append , prepend , store , split , trim , length , fromsymbol and tosymbol. The default value is 'append'., f 54
click for details:
-
convert symbols to/from numeric characters, f 23
see also:
In general , [list] will convert non-list messages (such as "set 5") to lists (such as "list set 5") automatically. Here's more about lists in Pd:, f 67
Neither of these objects promote non-list messages to lists (that would make little sense in this context)., f 32
These allow you to do string manipulations (such as scanning a filename for '/' characters). They convert a list of numbers (which might be ASCII or might be unicode if , for example , they represent a filename on a non-ASCII machine) to or from a symbol., f 79
convert symbols to and from lists of numeric character codes, f 33
<= click
- convert from symbols to lists of numeric character codes
NONE.
symbol - symbol to be converted to a list of character codes., f 61
list - list of converted character codes.
NONE.
- convert from list of numeric character codes to symbols.
list - list of character codes to convert to a symbol.
symbol - converted symbol from list of character codes., f 61
outputs an empty symbol
<-- a bang is zero element list and
For an alternative to manipulate generic messages and not only symbols , see:, f 49
You can use [makefilename] to convert floats
Some examples showing how to use these objects to compose and/or use variable length messages., f 32
- manage lists (defaults to [list append])
The [list] object can build , store and manage lists in many ways. The first argument sets its function , see details below.
updated for Pd version 0.57
- iterate through a list
... etc
<= click
anything -
- iterate through a list
messages to be iterated.
float - sets iteration size.
1) float - iteration size (default 1).
list - iterated element(s).
list - index at iteration points.
number , it's a list., f 22
<-- if the first item is a
non-list messages are converted to lists
floats/symbols are one element lists
size
<-- creation arg inits size (default 1)
a bang is a zero element list (so nothing happens)
The [list foreach] object iterates through a list according to a given size (default and minimum size is 1). The right outlet outputs the index of the iteration points. For a iteration size of 1 this is a sequence from 0 to list_size-1 , for a iteration size of 2 you have a sequence of 0 , 2 , etc... and if the remainder is less than the list iteration size , the smaller output is also given., f 75
- iterate through a list
Negative iteration sizes are possible and makes it iterate throught the list in reverse order., f 75
reverve order
... etc
<= click
anything -
- join a list into a symbol
symbol - sets delimiter symbol.
symbol - joined symbol.
messages to joined intop a symbol.
1) symbol - delimiter symbol (default: 'space').
number , it's a list., f 22
<-- if the first item is a
non-list messages are converted to lists
floats/symbols are one element lists
- join a list into a symbol
The [list join] object joins a list into a symbol with a given delimiter (a space , by default). The delimiter can be set via an argument or the right inlet as a symbol., f 75
a bang is a zero element list (so an empty symbol is output), f 30
(note that a float becomes a symbol)
<-- creation arg inits delimiter (default: space)
delimiter
empty symbol (no delimiter)
space (escaped by a backslash)
<= click
- unjoin a symbol into a list
symbol - sets delimiter symbol.
1) symbol - delimiter symbol (default: 'space').
symbol -
symbol message to be unjoined.
list - unjoined symbol into a list.
- unjoin a symbol into a list
The [list unjoin] takes a symbol and unjoins it into a list. It needs given a delimiter which can be set as the argument or via the right inlet (by default we have a space)., f 75
a bang is an empty list and is output
<-- creation arg inits size (default space)
empty symbol , no delimiter , all characters are unjoined, f 27
space (escaped by a backslash)
delimiter
- join a list into a symbol
- unjoin a symbol into a list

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
(keine Quellen mit ausgehenden Kanten gefunden)
```

## Objekte

- `list` ×4
- `print message`
- `list x.wav 48000`
- `read \$1 \$2`
- `set x.wav 48000`
- `x.wav 48000`
- `list 48000 x.wav`
- `48000 x.wav`
- `print number-first`
- `message`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `list append` ×4
- `list prepend` ×4
- `list trim` ×5
- `list split` ×3
- `1 2 3` ×8
- `list cis boom bah` ×8
- `walk the dog` ×7
- `print trim` ×2
- `1 x y` ×2
- `55` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×4
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0` ×8
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×11
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×13
- `cnv 1 500 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `10 0 0 0 - - - 0` ×10
- `symbol cat`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×26
- `5 0 0 0 - - - 0` ×12
- `list x y z` ×3
- `go dog go` ×3
- `4 5 6 and 7` ×3
- `35 0 0 0 - - - 0` ×5
- `print append`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0` ×7
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×10
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×10
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `list append x y z`
- `4 0 5 0 - - - 0`
- `print split1`
- `1 2` ×3
- `1` ×4
- `1 2 3 4` ×2
- `1 2 so are you` ×3
- `20 0 0 0 - - - 0` ×3
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0` ×3
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 570 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×4
- `symbol a` ×3
- `route bang` ×3
- `print split3`
- `print split2`
- `list split, f 15`
- `print prepend`
- `list prepend 1 2 3, f 19`
- `250`
- `500`
- `750`
- `1000`
- `t l l` ×2
- `print start` ×2
- `list split 1, f 16`
- `del` ×2
- `print bang`
- `0 250 250 500`
- `print done` ×2
- `list store, f 28`
- `append \$1`
- `50 0 0 0 - - - 0` ×2
- `list append, f 14`
- `t l`
- `250 57`
- `500 52`
- `750 55`
- `list split 2`
- `print pitch`
- `60 0 0 0 - - - 0` ×2
- `unpack f f`

_… 72 weitere Objekt-Typen (siehe .pd.txt)_

