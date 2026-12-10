# text-object-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/text-object-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/text-object-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/text-object-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 696 |
| Verbindungen | 182 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 31 |

## Beschreibung

see also:
The text object's first argument sets its function:, f 27
creation arguments:
read from a file, f 10
bang to output a pointer to a scalar (struct) containing the text - see first outlet below, f 45
send pointer to a named receive object
Numbers come before symbols , which are sorted alphabetically (details such as case sensitivity (does 'b' come before 'A'?) may depend on operating system). Shorter lines come before longer ones that match the entire shorter lines. As a special case empty lines come before anything else.
<= click
send <symbol> - send pointer to a named receive object, f 68
pointer - a pointer to the scalar containing the array.
- create , store , and/or edit texts
-k: saves/keeps the contents of the text with the patch.
1) symbol - set text name.
bang - output a pointer to the scalar containing the text., f 59
read <symbol> - read from a file (with optional -c flag)., f 68
write <symbol> - write to a file (with optional -c flag)., f 69
sort - sort the text contents., f 59
click - open text window., f 60
close - closes the text window., f 60
anything - outputs "updated" when text changes.
clear - clear contents of the text., f 60
set <anything> - set text, f 69
- create , store , and/or edit texts
an optional -c flag allows you to read or write to/from a file interpreting carriage returns as separators., f 55
|
V
open (to see and edit text) and close text window
- click on the object to open and see/edit text
First outlet is pointer to a "text scalar" containing the text , which is output when the object is sent a "bang". For example , here's machinery for printing out the first message of the text., f 74
[text define] maintains a text object and can name it so that other objects can find it (and later should have some alternative , anonymous way to be found). A text contains messages separated by commas and semicolons., f 98
- without arguments it defaults to [text define]
"~" expands to home directory in both the read and write messages. You can also use these objects:, f 39
write to a file -------->
set text (use backslash to escape commas and semicolons)
clear it all
sort the contents , details here:
optional -k flag to keep contents
optional name - the object also binds to this name , hence you can send messages to it:, f 52
Second outlet notifies you when text changes. As of Pd 0.48 this only outputs the message "updated" when you change the text in the editor window and save it (but this might be extended to offer more information in the future)., f 61
arguments: name of the text object or "-s struct-name"
examples showing field selection:
next optional arg to set starting field number (first inlet -- none to specify whole line), f 46
next optional arg to set inlet 2 (number of fields , defaults to one), f 68
<= click
-s <symbol , symbol>: struct name and field name of main structure., f 66
float -
symbol - text name if no flags are given (default: none).
symbol - set text name., f 49
pointer - pointer to the text if -s flag is used.
- read and output a message.
float - specify message number and output (0 for first lmessage)., f 65
float - starting element number (-1 for the whole message).
float - specify number of elements.
list - a message from text or elements from it.
message type: 0 if terminated by a semicolon , 1 if by a comma , or 2 if the message number was out of range., f 53
float - initial number of elements (default: 1)., f 56
float - starting element number (default: -1)., f 56
[text get] reads the nth message from the named text and outputs it , or optionally reads one or more specific fields (atoms) from the message. A message is a list separated either by a comma or a semicolon. Semicolons also split messages into different lines., f 93
specify message number (0 for first message)
starting element number (-1 , the default , gives the whole message), f 67
specify number of elements (1 by default , but ignored if whole message), f 71
set another text by name or pointer
"type" is 0 if terminated by a semicolon , 1 if by a comma , or 2 if the message number was out of range.
read element number 1 (zero for first element), f 25
read 3 elements starting at element 1, f 15
click on the object to see messages
- read and output a message
here's how to access texts inside data structures:, f 27
find another text by name or pointer, f 18
arguments: name of the text object or "-s struct-name", f 30
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 66
- get number of messages or elements.
bang - output the number of messages., f 45
float -
set message number and output its length or -1 if message number is out of range., f 41
float - number of messages or message's length.
symbol - text name if no flags are given (default: none).
[text size] reports the number of messages in the text or the length of a specified message.
bang for number of messages
float for length of nth message (outputs -1 if message number is out of range), f 43
- get number of messages or elements
list to write into the text
arguments: name of the text object or "-s struct-name"
find another text by name or pointer
<= click
-s <symbol , symbol>: struct name and field name of main structure., f 66
float -
float -
symbol - set text name., f 48
pointer - pointer to the text if -s flag is used.
NONE.
1) symbol - text name if no flags are given (default: none)., f 61
- replace or add a message.
list - a message to add or replace.
message number to replace or add (if greater than the number of messages)., f 51
element number to start replacing , or replace whole message if negative., f 54
2) float - set message number (default: 0)., f 57
3) float - set element number (default: -1)., f 57
- replace or add a message
[text set] replaces the nth message with the incoming list. If the number n is greater than the number of messages in the text , a new line and message is created separated by semicolons., f 83
<-- click to see text
message number - use a large number to append a line
element number - if 0 or positive , replace text starting at this element , or if negative (or not supplied) , replace whole message, f 64
next optional arg to set inlet 1 (message number), f 54
next optional arg to set inlet 2 (element number , defaults to -1: whole line), f 54
If inlet 2 is unset or set to a negative number , the entire message is replaced , but if it is set to 0 or more to specify a starting field , the line is not resized - instead , as many items are replaced as were already in the list. In this case , an out-of-range element number will not work and a warning is printed on the terminal window., f 92
(click for details), f 11
read and output a line
replace or add a line
get number of lines
In Pd a "text" refers to a list of atoms that can include commas , semicolons , and dollar-sign constructs - anything that can go in a message box or a patch (as a saved file). You can use them to store a semicolon-separated list of lists , or as messages to "execute" as in a sequencer or message box., f 62
convert to list
find another text by name or pointer, f 18
arguments: name of the text object or "-s struct-name", f 30
output list
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 66
- convert text to a list.
bang - output contents as a list.
list - contents of text as a list.
symbol - text name if no flags are given (default: none).
- convert text to a list.
[text tolist] outputs the entire contents as a list. Semicolons , commas , and dollar signs are output as symbols (and so , if symbols like " , " are encountered , they're escaped with backslashes)., f 66
N.B.: text-1 is defined in [pd define] subwindow.
text-size is defined in [pd size].
This is a good way to export and store the data as a single list , and also a way to save the contents with [savestate] in an abstraction., f 42
see:
click here to see contents
find another text by name or pointer, f 18
set contents of text
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 66
list - sets contents of text from given list.
- convert from list.
NONE
symbol - text name if no flags are given (default: none).
- convert from list.
[text fromlist] converts a list such as [text tolist] would output and fills the text with it. Whatever the text had previously contained is discarded.
see:
This is a good way to import the data from a stored list , which can also be recalled from a [savestate] in an abstraction., f 42
convert from list
find another text by name or pointer
arguments: name of the text object or "-s struct-name", f 55
click to open:
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 66
list - search key, f 40
2) list -
- search for a message.
float - found message number or -1 if not found.
search element number optionally preceded by ">" , ">=" , "<" , "<=" , or "near"., f 49
range <float , float> -
onset and range of searched messages (onset indexed from 0), f 44
1) symbol - text name if no flags are given (default: none)., f 61
matches first message (number 0)
- search for a message.
[text search] outputs the number of the message that best matches a search key. By default it seeks a message whose leading elements match the incoming list., f 79
doesn't match first element of any message so -1
matches message number 2
if two messages match only the first is output (but see below for finding best matches)., f 46
matches two elements of message number 2
fails on second element so no match
... then optional element numbers (starting from 0) optionally preceded by ">". ">=" , "<" , "<=" , or "near".
messages 1 , 2 , and 3 match , but 2 wins because its first element (4) is closest to the search key 2, f 51
nobody's first element is greater than 10
If the search pattern (the incoming list) has more elements than we have specified search elements , extra search patterns match succeeding elements starting from the last one give as an argument. So for example if there are no arguments we look for matches to any number of elements starting from the beginning of the message in the text., f 42
Here we ask for element 2 to equal 3 and elements starting at 0 to be 'near' the following arguments., f 41
element 2 is 3 and element 0 nearest 3
Here message 2 wins because its element 0 is nearer to 3 , notwithstanding that its element 1 is farther from 1, f 40
here we ask to match both element 0 and 3 exactly. In element 3 we're testing symbols for equality., f 50
matches 1 & 3 , both are equally good , so 1 wins , unless you narrow the range, f 48
narrow between 2 and 4, f 7
Match a message for which the search key is greater than the element zero of that message. The message getting closest to the key wins. You can also use the 'range' message to narrow the search , which takes an offset and number of messages., f 68
here messages 0 and 2 tie over 2.5 (1 and 4 are equally far from it) so message 0 whose second element is closer to 1 wins., f 42
sequencer/message-sender
specify another text by name or pointer
set values for \$1 , \$2 , etc
lists
-g to specify global mode (each line begins with a symbolic destination), f 45
creation arguments:
name of the text object or "-s struct-name", f 45
-t <tempo> <units> initializes tempo as with the "tempo" message above., f 45
click to see the sequence:
These symbols can also be preceded by "per" (as in "permin" , "permsec" , etc.) In this case , 60 permin means 1/60 min (hence , the same as 'BPM')., f 78
- millisecond (msec for short) ; - seconds (sec) ; - minutes (min) ; - samples (samp) - depends on the sample rate the patch is running, f 67
Wait times are in units of 1 millisecond by default , but you can change this with the "-t" flag or "tempo" message (as in [timer] , [delay] and [metro]) , which take a different tempo number and a time unit symbol. Possible symbols are:, f 77
Changing the tempo while the sequencer is running in auto mode takes effect right away and changes the tempo for the remaining portion of the current wait time., f 75
stop the sequence (when in auto mode)
set tempo unit for delay times. See also at right and possible messages here:, f 40
floats , symbols and lists do the same as 'bang' but temporarily override 'args' with list's elements, f 52
rewind
click to see the sequence:, f 13
sequence:
sequence:
set 2x tempo
The -g flag (which must be given after specifying the text with a name or a "-s" argument) specifies that the text contains messages to send to global symbols. Messages beginning with symbols are sent to the corresponding receive (or other named object). Leading numbers are then interpreted as waits. If you use "bang" to sequence the text the waits will be output as lists for you to interpret as you wish. If you send an "auto" message , waits that consist of a single number are interpreted as delay times in milliseconds (but waits with 2 or more arguments are treated as in "bang"). Here the two waits are "1000" and "500 1500"., f 67
Alternatively , with the "-w" flag (with or without "-g" but most usefully without) , you can specify a symbol that tags an entire message as a wait. Here the three outlets are for lists (regular messages) , waits , and a bang at end of sequence - waits are only output in 'auto' mode if more than one element or a symbol is given., f 75
If you want to use leading numbers in messages as waits without having to specify "-g" , specify "-w 3" for example and up to 3 leading numbers (fewer if there's a symbol among the first 3 items) will be taken as a wait. Waits specified this way can only have numeric elements (while waits specified with a symbol tag as above could have symbols too if desired.) Here we use "-w 1" so the "auto" feature can simply sequence a list of numbers:, f 70
<== see more examples here
<= click
symbol - set array name., f 49
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 66
- sequencer/message-sender.
args <list> - set values for \$1 , \$2 , etc in the text., f 71
step - output next line., f 64
list -
same as bang but temporarily override 'args' with list's elements (a bang is a 0 element list , btw)., f 57
auto - automatically sequence interpreting waits as delay times., f 64
stop - stops the sequence when in auto mode., f 64
tempo <f , sym> - set tempo value (float) and time unit symbol., f 74
-g: sets to global mode (with symbolic destinations)., f 66
-w <symbol>: sets symbols that define waiting points., f 66
-w <float>: sets number of leading floats used as waiting points., f 66
-t <float , symbol>: sets tempo value and time unit., f 66
list - messages from the sequence or waits if -g flag is given., f 64
list - waits if -w flag is given (which creates a mid outlet)., f 64
bang - when finishing the sequence.
line <float> - set line number (actually "message number" , from 0)., f 72
bang - output all messages from current to next waiting point., f 64
1) symbol - text name if no flags are given (default: none)., f 61
automatically sequence , interpreting waits as delay times (see examples below)., f 42
- sequencer/message-sender
[text sequence] outputs messages from a text buffer , either to an outlet or as messages to named destinations. The text is interpreted as a sequence of lists , and possibly some interspersed waiting instructions (called "waits" here). You can ask for one message at a time ("step" message) , or to proceed without delay to the next wait ("bang") , or to automatically sequence through a series of waits (with each wait specifying a delay in milliseconds), f 96
output next message
This is a zero length list. It output all messages starting from current one to next waiting point. But note there aren't any waits in this example so all lines are output sequentially , which is a way to 'dump' all messages from the text., f 80
-w <symbol> specifies that messages beginning with the symbol are waiting points, f 45
-w <number> specifies that every message's leading n atoms are used as a waiting point, f 45
set current line number (actually "message" number - counting from 0). The term 'line' is misleading because messages separated by commas also count and are part of the same "line"., f 82
delete a line or clear
find another text by name or pointer
argument: name of the text object or "-s struct-name"
clear whole text
click below to get original text back:
<= click here to see text
<= click
-s <symbol , symbol>: struct name and field name of main structure., f 66
symbol - set text name., f 48
pointer - pointer to the text if -s flag is used.
float - message number to delete (negative deletes all text)., f 62
NONE.
- delete a message or clear text.
1) symbol - text name if no flags are given (default: none)., f 61
[text delete] deletes the nth message.
delete message number 2 (counting from 0)
- delete a message or clear text
insert a line
find another text by name or pointer
click below to get original text back:
insert after end
list to insert into the text
arguments: name of the text object or "-s struct-name"
one optional arg to set inlet 1 (line number)
<= click
-s <symbol , symbol>: struct name and field name of main structure., f 66
float -
symbol - set text name., f 48
pointer - pointer to the text if -s flag is used.
- insert a line.
list - a line to insert.
NONE
message number to insert., f 51
2) float - set message number (default: 0)., f 57
1) symbol - text name if no flags are given (default: none)., f 61
- insert a message.
[text insert] inserts a message.
insert before message number 2 (counting from 0)
click here to see text:
This just draws a frame around the text
draws text z at coordinates (15 , 0) with color 900 (red), f 28
fields 'x/y' for coordinates and 'z' for text
We have one datum (above) whose "z" field is text., f 25
bug - saving multi-line texts inside structures, f 24
get text line
set line
set text
A simple example showing how to access text in data structures via pointers. In this case you need the "-s" flag followed by the struct name and text field., f 46
open first example of the 4.Data.Structure section., f 25
<= open to see scalar
To know more about Data Structures , how to handle pointers and see examples , please refer to the 4.data.structures section of the Pd tutorials., f 50
<= click
symbol -
Open specific references in each subpatch detailing each function on parent patch., f 41
sets the function of [text] , possible values: define , get , set , insert , delete , size , tolist , fromlist , search and sequence. The default value is 'define'., f 54
- manage a list of messages
Updated for Pd version 0.49
search for a line
create , set , store , sort and edit, f 19
- manage a list of messages (defaults to [text define]), f 27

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

- `list` ×2
- `text` ×3
- `text define` ×3
- `clear`
- `read text-object-help.txt`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×8
- `t b p`
- `text get -s text t`
- `0` ×7
- `print` ×5
- `list trim`
- `text define -k text-1`
- `write -c /tmp/test-cr.txt`
- `print notify-outlet`
- `click`
- `close`
- `send text-send`
- `r text-send`
- `sort` ×2
- `text define text-sorting`
- `set zz \\\; yy \\\; 1 2 \\\; 1 2 3 \\\; 1 \\\; 2 \\\;`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0` ×7
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×12
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #000000 #000000 0` ×4
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×12
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×10
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0` ×10
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0` ×10
- `cnv 1 725 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `write ~/test.txt`
- `savepanel`
- `openpanel`
- `set 1 2 \\\, 3 \\\; 4 5\\\, 6 \\\;`
- `\; text-1 clear`
- `loadbang` ×3
- `text get` ×3
- `5 0 5 0 - - - 0` ×3
- `2` ×10
- `1` ×7
- `print type` ×2
- `3` ×3
- `4` ×3
- `text define -k text-get`
- `text get text-get`
- `5 0 0 0 - - - 0` ×15
- `text get text-get 1`
- `symbol text-get` ×2
- `15 0 0 0 - - - 0`
- `text get text-get 1 3`
- `11 0 0 0 - - - 0` ×4
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0` ×9
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0` ×3
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×8
- `cnv 1 550 1 empty empty 4th: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 800 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `scalar`
- `text size` ×3
- `text define -k text-size`
- `text size text-size`
- `5 0 10 0 - - - 0`
- `symbol text-size` ×2
- `cnv 1 575 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0` ×3
- `text set` ×3
- `6 0 0 0 - - - 0`
- `list x y z w` ×2
- `1 2 3` ×2
- `12 23 34 45 56 56` ×2
- `text define -k text-3`
- `text set text-3, f 22`
- `1e+15`
- `cnv 1 675 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `text tolist` ×3
- `text tolist text-1`
- `61 0 0 0 - - - 0`
- `cnv 1 512 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `savestate` ×2
- `text fromlist` ×3
- `text fromlist text-fromlist`

_… 91 weitere Objekt-Typen (siehe .pd.txt)_

