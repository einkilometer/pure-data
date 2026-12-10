# array-object-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/array-object-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/array-object-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/array-object-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 551 |
| Verbindungen | 117 |
| Verschachtelungstiefe | 3 |
| Canvas-Ebenen | 34 |

## Beschreibung

creation arguments:
optional name
optional size (100 by default)
optional -k flag to keep contents
optional "-yrange low high" to set the yrange
optional "-pix x y" to set the plot size
send pointer to a named receive object
note: if "-k" is given but no size is specified , the size is restored to whatever it may have been changed to using "resize" messages , but if there is a size argument given the restored array has the originally specified size.
<= click
- create an array.
bang - output a pointer to the scalar containing the array., f 60
send <symbol> - send pointer to a named receive object, f 69
-k: saves/keeps the contents of the array with the patch.
-yrange <float , float>: set minimum and maximum plot range.
-pix <float , float>: set x and y graph size.
2) float - size and also xrange (default: 100).
other messages -
messages to the array itself (check help file of graphical arrays)., f 53
pointer - a pointer to the scalar containing the array at bangs., f 64
1) symbol - array name (default: internal 'table#')., f 61
- create , store , and/or edit an array.
read from a file
write to a file
<- click to open examples.
For a list of all messages and examples , check the help file of a graphical array and the examples below, f 30
"~" expands to home directory in both the read and write messages. You can also use these objects:, f 33
Other messages are forwarded to the array itself , like you normally do by sending messages to the array name (via a [send] object for instance). So besides using a [send] object , you can just connect the message to the [array] object. Some examples of such messages are:, f 73
set all indexes to a constant value
[array define] maintains an array and can name it so that other objects can find it (and later should have some alternative , anonymous way to be found)., f 80
without any arguments , it defaults to [array define].
click to open/edit array:
output a pointer to the scalar containing the array
The pointer is to a structure template named 'float-array' and the array itself will be the field named 'z' , so that you can access it as shown here:, f 68
array size
array size
array size
- create , store , and/or edit one
- get or change size
- sum all or a range of elements
<= click
- output or set array size
bang - output the array size., f 45
float - set the array size., f 46
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 69
-f <symbol , symbol>: struct name and field name of element structure., f 69
1) symbol - array name if no flags are given (default: none)., f 61
float - array's size.
set size
output size
set name or pointer, f 10
[array size] outputs the size (if sent a bang) or sets the size (if sent a number)., f 64
creations arguments: either array name or "-s" and optional "-f" flags to refer to an array field in a data structure, f 40
("array-2" is defined in the [pd define] subwindow).
- output or set array size
accessing arrays inside data structures:
The first argument sets its function:
- optional number to initialize onset - default 0, f 61
- optional number to initialize number of points - default -1, f 61
creation arguments: either array name or "-s" and optional "-f" flags to refer to an array in a data structure, f 61
set name or pointer
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 67
-f <symbol , symbol>: struct name and field name of element structure., f 69
- output the sum of the array or a range selection.
float - onset (index to sum from , 0 is the start).
float - number or points to sum from onset (-1 is the end of array)., f 68
1) symbol - array name if no flags are given (default: none)., f 61
2) float - initial onset (default: 0).
3) float - initial number of points (default: -1 , end of array)., f 64
bang - output sum of given range of the array., f 49
float - the sum of the specified range at bangs.
- sum all or a range of elements
output sum
set onset (first index to sum from , zero for start of array)
number of points or -1 for until the end of the array
[array sum] outputs the sum of all or a selected range of elements of the array., f 40
("array-2" is defined in the [pd define] subwindow).
- optional number to initialize onset - default 0, f 61
- optional number to initialize number of points - default -1, f 61
creation arguments: either array name or "-s" and optional "-f" flags to refer to an array in a data structure, f 61
set name or pointer
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 67
-f <symbol , symbol>: struct name and field name of element structure., f 69
bang - output the elements of the array., f 49
float - onset (index to output from , 0 is the start).
float - number or points to output from onset (-1 is the end of array)., f 71
1) symbol - array name if no flags are given (default: none)., f 61
2) float - initial onset (default: 0).
3) float - initial number of points (default: -1 , end of array)., f 64
- get contents (all or a range) as a list.
list - array's elements for the given range at bangs.
output array's contents
onset (first index to output , zero for start of array)
number of points or -1 for until the end of the array
[array get] outputs all or a selected range of elements of the array as a list., f 56
("array-2" is defined in the [pd define] subwindow).
- get contents (all or a range) as a list
onset (first index to write to)
- optional number to initialize onset - default 0
creation arguments: either array name or "-s" and optional "-f" flags to refer to an array in a data structure
list of values to write to array
set name or pointer
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 67
-f <symbol , symbol>: struct name and field name of element structure., f 69
list - list of values to write to array
float - onset (index to set from , 0 is the start)., f 51
1) symbol - array name if no flags are given (default: none)., f 61
2) float - initial onset (default: 0).
NONE.
- set contents (all or a range) from a list.
[array set] sets values of an array from an incoming list , starting from a specified onset (0 by default). The size of the array is not changed - values that would be written past the end of the array are dropped., f 77
("array-2" is defined in the [pd define] subwindow).
- set contents (all or a range) from a list
- get contents as a list
- set contents from a list
- get a quantile
- optional number to initialize onset - default 0, f 61
- optional number to initialize number of points - default -1, f 61
same creation arguments
creation arguments: either array name or "-s" and optional "-f" flags to refer to an array in a data structure, f 60
number of points or -1 for end of array
onset
number of points
set name or pointer
set name or pointer
<= click
symbol - set array name., f 49
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 69
-f <symbol , symbol>: struct name and field name of element structure., f 69
- outputs the specified quantile.
float - array onset (o is the end of array).
float - number or points (-1 is the end of array)., f 51
symbol - set array name., f 49
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 69
-f <symbol , symbol>: struct name and field name of element structure., f 69
float - sets onset.
seed <float> - sets random seed.
float - set number of points (-1 is the end of the array).
1) symbol - array name if no flags are given (default: none)., f 62
2) float - initial onset (default: 0)., f 61
3) float - initial number of points (default: -1 , end of array)., f 64
1) symbol - array name if no flags are given (default: none)., f 62
2) float - initial onset (default: 0)., f 61
3) float - initial number of points (default: -1 , end of array)., f 64
float - quantile (between 0 and 1).
- array as weighted probabilities.
bang - get index with a probability weighted by its value.
float - weighted random index value from the array at bangs.
float - array's quantile at bangs.
index
generate a random value
onset (first index , zero for start of array)
index
- outputs the specified quantile
- array as weighted probabilities
set seed , see -->
Seeds are kept locally , which means that if two [array random] objects are seeded the same they will have the same output. Conversely , you can seed the same [array random] object twice with the same seed to repeat the output., f 52
If you don't supply a seed each [array random] object gets its own seed., f 52
index
index
Pseudo random number generators aren't true random number generators. Instead , an algorithm is used to provide a sequence of numbers that seems random. The same sequence can be reproduced if you set a "seed" value , which can be any integer number., f 52
WARNING: Nothing is known about the quality of this pseudo random number generator. It isn't any standard one!, f 37
quantile (between 0 and 1 , values outside are clipped), f 27
The [array quantile] object outputs the specified quantile by interpreting the array as a histogram. The input is from 0 to 1 and the output is from 0 to "array size - 1" , so the 0.5 quantile is the median. Input outside the 0-1 range is clipped to the array's extremes (0 and 99 in this example). The [array random] object generates pseudo-random numbers from 0 to 1 and outputs its quantile , so the index outputs have probabilities proportional to their values in the table (which is then treated as probability density function)., f 87
A Gaussian distribution (aka normal distribution), f 25
When generating random values to the right , given the gaussian bell shape of the array , the probability of the middle indexes are higher than the lower and upper ones. This is also known as a "weighted" random., f 37
The [array quantile] object generalizes the [array random] function allowing you to use the same source of randomness on several arrays , for example. So here we have a single [random] object feeding two [array quantile] objects.
clear
The example below creates a histogram from a MIDI note input , or use the number box to feed it. Then we use [array random] to output weighted random values according to the histogram., f 61
weighted random
creation arguments: either array name or "-s" and optional "-f" flags to refer to an array in a data structure
set name or pointer
onset
number of points
value
index
<= click
symbol - set array name., f 46
pointer - pointer to the array if -s flag is used.
-s <symbol , symbol>: struct name and field name of main structure., f 67
-f <symbol , symbol>: struct name and field name of element structure., f 69
- output minimum and maximum values of an array
float - minimum or maximum value
float - index of found value
1) symbol - array name if no flags are given (default: none)., f 62
2) float - initial onset (default: 0)., f 61
3) float - initial number of points (default: -1 , end of array)., f 64
bang - finds minimum or maximum., f 52
float - onset (index to search from , 0 is the start).
float - number or points to search (-1 is the end of array)., f 61
find minimum
find maximum
- find highest value in the array
- find lowest value in the array
- number to initialize onset - default 0
- number to initialize number of points - default -1
[array max] and [array min] find the maximum and minimum values in the array , respectively. The first outlet is the min or max value and the second is the index (the x location of the found value). The search may be restricted to a sub-domain of the array by specifying the "onset" and "number of points"., f 79
onset (0 for start)
number of points (-1 for the end of the array)
updated for Pd version 0.52
<= click
- define , access and manipulate arrays
symbol -
For specific references , go to parent patch and open the subpatches detailing each function., f 48
sets the function of [array] , possible values: define , size , sum , get , set , quantile , random , max and min. The default value is "define"., f 54
- find highest value
- find lowest value
see also:
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
- array as weighted probabilities
click for details:
plot the 'z' array.
[struct] with x/y coordinate fields and an array field named 'z' , whose template is the built in 'gloat' template., f 48
We have one datum... right-click for properties to see contents., f 32
plot the 'z' array.
[struct] with x/y coordinate fields and an array field named 'z' , whose template is defined in [pd element-struct2], f 42
A structure whose array has (x , y , w) triples - right-click to see contents., f 40
sum of all the 'w' values in the array
open first example of the 4.Data.Structure section., f 20
[array] can also reference arrays within structures via pointers. The "-s" flag takes two arguments , specifying the data structure's template and the field within it that contains the array. By default the array should be a simple floating point array (using the template "float" for the array elements) but you can override that using "-f" as shown further down., f 82
sum of all the values in the array ('z' field)
traverse and get pointer to the first element, f 24
send pointer to the scalar containing the array
"-s" flag specifies struct name and field name
Using an additional '-f' flag we can specify which field in the array we're referring to. In this example the array has (x , y , w) triples (in [struct element-struct2]) , the "-f" flag specifies the element's struct name and the 'w' field., f 85
<----
click for the array -->
the structure -->
<-- click for the array
<-- main structure
<-- element structure
To know more about Data Structures , how to handle pointers and see examples , please refer to the 4.data.Structures section of the Pd tutorials., f 50
- manage arrays (defaults to [array define])
In Pd an array may be part of a "garray" (a graphical array of numbers) or appear as a slot in a data structure (in which case the elements may be arbitrary data , not necessarily just numbers). The [array] object can define an array (so far just of numbers but maybe later arbitrary data structures) or access an array defined elsewhere to get or change its size , set or read its elements , and more (see details below)., f 72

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

- `array define array-1`
- `r array-send` ×2
- `5 0 0 0 - - - 0` ×13
- `getsize float-array z` ×2
- `array size -s float-array z`
- `array define -k array-2 10`
- `send array-send`
- `array define -yrange -4 4 array-3 10`
- `array define -pix 800 400 array-4 16`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×12
- `array` ×3
- `trigger bang pointer`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0` ×6
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×8
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×10
- `array define` ×3
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0` ×8
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0` ×8
- `cnv 1 725 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `const 0` ×2
- `read array-object-help.txt`
- `write array-object-help.txt`
- `resize 100`
- `inlet` ×3
- `pdcontrol` ×3
- `dir` ×3
- `pack s s` ×2
- `loadbang` ×2
- `\; pd open \$1 \$2` ×2
- `makefilename %s/../2.control.examples` ×2
- `15.array.pd` ×2
- `16.more.arrays.pd` ×2
- `outlet`
- `write ~/test.txt`
- `savepanel`
- `openpanel`
- `array size` ×3
- `5 1 100 0 - - - 0` ×2
- `print`
- `symbol array-2` ×7
- `symbol array-1`
- `cnv 1 515 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0` ×7
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #000000 #000000 0` ×4
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×8
- `array size array-2`
- `array sum` ×3
- `array quantile` ×3
- `5 0 10 0 - - - 0` ×2
- `5 -1 10 0 - - - 0` ×2
- `array sum array-2`
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0` ×6
- `cnv 1 625 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×3
- `array get` ×3
- `array get array-2`
- `70 0 0 0 - - - 0`
- `print array-get`
- `array set` ×3
- `array set array-2`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0` ×2
- `cnv 1 575 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×3
- `45 0 0 0 - - - 0`
- `-0.1 0.7 0.3 -0.4 0.3 -0.9 0.9 0.1 0.4 -0.5`
- `array random` ×3
- `5 0 100 0 - - - 0` ×8
- `array quantile array-5, f 14`
- `5 -1 100 0 - - - 0`
- `array random array-5, f 12`
- `cnv 1 550 1 empty empty 4th: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 675 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `seed 1.54312e+07` ×2
- `array random array-5` ×2
- `print random` ×2
- `seed 156`
- `8 -1 100 0 - - - 0`
- `random 100`
- `bng 18 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `/ 99`

_… 39 weitere Objekt-Typen (siehe .pd.txt)_

