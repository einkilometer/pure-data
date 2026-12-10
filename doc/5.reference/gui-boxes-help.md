# gui-boxes-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/gui-boxes-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/gui-boxes-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/gui-boxes-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 258 |
| Verbindungen | 57 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 22 |

## Beschreibung

more details:
A width of one gives a clickable toggle switch, f 23
Note that if you select a width of 0 , the number box will actually have a minimum width of 3 digits and grow as needed to hold the typed or received number. A specific width is more CPU efficient though., f 58
see also:
(toggle from iemguis)
width of 0 -->
<-- default (5 characters)
<-- width of 7
<-- click
The width is 5 characters by default. If the number has more characters , the box shows ">" as the last character to indicated it didn't fit. Note that floating point numbers get truncated without indication , unless it contains scientific notation., f 59
You can give it a label and place it in 4 different preset positions:, f 36
The properties also allows you to set a send and receive symbol , in which cases the inlet/outlet are removed (so no connections are possible anymore). This way , the object can communicate to [send] and [receive] objects., f 49
<-- send symbol \$0-number
<-- receive symbol \$0-number
You can right click on the object and ask for the properties window to change its parameters., f 47
The subpatches below offer details on each parameter from the properties window., f 43
(range from -10 to 10)
By default , the number box has no range limits , but you can define a range with a lower and upper limit values. Note that this limit is only for clicking and dragging. Numbers outside this range are accepted if you type it in or receive it via the inlet.
and also type a value outside the range, f 15
Setting the lower and upper range to the same value (like "0" , "0" - the default) removes the limit. Note that a ridiculously large number becomes infinity (negative infinity is also possible). The number box will display these and also 'NaN' (Not a Number)., f 55
infinity
nan
click and drag -->
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: width , lower/upper limits , label and send/receive symbols., f 49
Loading arguments in properties:
By default , when you create a box , it'll use the font size that your patch is using. In this case it is "12". You can change the size settings in the properties. The 'auto' setting (the default) also automatically changes the font size of the atom box if you change your patch's font. In other cases , it uses a specific font and keeps it no matter if you change the patch's font or not. Below , we have a size of "36". The font setting also affects the label., f 56
<-- right click for properties
By default the width is 10 characters. If the symbol box tries to display a larger symbol , it gets truncated and the last displayed character is ">".
Note that if you select a width of 0 , the symbol box will actually have a minimum width of 3 characters and grow as needed to hold the typed or received symbol - A specific width is more CPU efficient though.
<-- default (10 characters)
<-- width of 15
You can give it a label and place it in 4 different preset positions:, f 35
The properties also allows you to set a send and receive symbol , in which cases the inlet/outlet are removed (so no connections are possible anymore). This way , the object can communicate to [send] and [receive] objects., f 49
<-- send symbol: \$0-symbol
<-- receive symbol: \$0-symbol
You can right click on the object and ask for the properties window to change its parameters., f 47
The subpatches below offer details on each parameter from the properties window. The properties window is the same as the number box's and the behavior is basically the same. One main difference is that the "limits" are not valid for the symbol box., f 53
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: width , label and send/receive symbols., f 49
Loading arguments in properties:
By default , when you create a box , it'll use the font size that your patch is using. In this case it is "12". You can change the size settings in the properties. The 'auto' setting (the default) also automatically changes the font size of the atom box if you change your patch's font. In other cases , it uses a specific font and keeps it no matter if you change the patch's font or not. Below , we have a size of "36". The font setting also affects the label., f 74
<-- right click for properties
more details:
set only - don't output
messages beginning with a number are implicitly understood as lists, f 35
"set" message changes contents but doesn't output them, f 30
updated for Pd version 0.52
more details:
Note that if you select a width of 0 , the list box will actually have a minimum width of 3 characters and grow as needed to hold the typed or received symbol. A specific width is more CPU efficient though.
By default the width is 20 characters. If the list box tries to display a larger symbol , it gets truncated and the last displayed character is ">".
<-- default (20 characters)
<-- width of 10
You can give it a label and place it in 4 different preset positions:, f 35
The properties also allows you to set a send and receive symbol , in which cases the inlet/outlet are removed (so no connections are possible anymore). This way , the object can communicate to [send] and [receive] objects., f 58
<-- send symbol: \$0-list
<-- receive symbol: \$0-list
You can right click on the object and ask for the properties window to change its parameters., f 47
The subpatches below offer details on each parameter from the properties window. The properties window is the same as the number box's and the behavior is basically the same. One main difference is that the "limits" are not valid for the symbol box., f 53
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: width , label and send/receive symbols., f 49
Loading arguments in properties:
By default , when you create a box , it'll use the font size that your patch is using. In this case it is "12". You can change the size settings in the properties. The 'auto' setting (the default) also automatically changes the font size of the atom box if you change your patch's font. In other cases , it uses a specific font and keeps it no matter if you change the patch's font or not. Below , we have a size of "36". The font setting also affects the label., f 74
(range from -10 to 10), f 12
and also type a value outside the range, f 15
infinity
Setting the lower and upper range to the same value (like "0" , "0" - the default) removes the limit. Note that a ridiculously large number becomes infinity (negative infinity is also possible). The list box will display these and also 'NaN' (Not a Number)., f 55
nan
By default , the list box has no range limits , but you can define a range with a lower and upper limit values. This is just like the number box and affects numbers only. Note that this limit is only for clicking and dragging. Numbers outside this range are accepted if you type it in or receive it via the inlet., f 64
click and drag -->
<-- right click for properties
you can drag the numbers up and down individually , and/or double click to edit just one element., f 36
see also:
- list box
- number atom box
- symbol atom box
GUI object boxes to display and edit numbers , symbols , or lists., f 64
<= click
- number atom box
NONE
float - set and output value.
set <float> - set value.
float - number value.
NONE
- symbol atom box
symbol - set and output value.
set <symbol> - set value.
symbol - symbol value.
- list box
NONE
list - set and output value.
set <list> - set value.
list - symbol value.
bang - output value.
bang - output value.
bang - output value.
Symbol atom boxes are like number boxes but hold a symbol instead of a number:, f 58
List boxes hold arbitrary combinations of numbers and symbols:, f 38
output list
set and output a symbol value
output symbol
set to an empty list (normally treated as a bang in Pd), f 30
click and drag -->
(or shift+click and drag)
If the objects receive a proper message (like a float message for the number box below) , they get displayed and pass through. A "set" message updates but doesn't output. A bang outputs its holding value. See the Number atom box below:, f 71
The number atom box object toggles between 0 and a non zero value If you click on a number box while pressing "control" (in Linux or Windows) or "command" (Mac). The non zero value is the last non zero value that the box holds (by default , this value is "1")., f 66
lists starting with a symbol must be preceded by the "list" selector to disambiguate them, f 30
You can also change a numeric value upward or downward by clicking and dragging. Shift-click changes the value in hundredths instead of units. This works for both number boxes and individual numbers in a list box., f 71
These GUI (Graphical User Interface) objects display and send atoms or lists. An atom is a single element message (symbol or float). A list is composed of more than one atom and can hold floats and/or symbols. These objects may be created by selecting "number" (etc.) from the "put" menu. The contents can be changed while the patch is in "run" mode (as opposed to "edit" mode) , so these are useful as controls and displays in a finished patch., f 71
Clicking on the object activates it (indicated via a thicker border). Clicking outside the box deactivates it. When active , you can hit enter to output the current value (this can be done multiple times). You can also type new values (using backspace to correct typing is allowed) and hit enter to validate and output them. You can cancel the typing action by reclicking on the object (to keep it activated) or outside it (to deactivate it). Double-clicking activates a text editor so that you can navigate with arrows and use backspace/delete or click and drag to select contents to cut/copy/paste (then also hit enter when done)., f 71
Note that floats are represented in the number and list boxes with the '%g' format and its default precision , check the help file of [makefilename] for details., f 61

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

msg „set hi“
└─▶ symbolatom #4  (inlet 0: Symbol)
    └─▶ print symbol box  (inlet 0: beliebige Nachricht)

msg „symbol hello world“
└─▶ symbolatom #4  (inlet 0: Symbol)

msg „1 2 3 foo 5“
└─▶ listbox #13  (inlet 0: Liste)
    └─▶ print list box  (inlet 0: beliebige Nachricht)

msg „list wombat weasel wallaby“
└─▶ listbox #13  (inlet 0: Liste)

msg „set 4 dog 5 6 donkey“
└─▶ listbox #13  (inlet 0: Liste)

bng #32
└─▶ floatatom #0  (inlet 0: Wert)
    └─▶ print number box  (inlet 0: beliebige Nachricht)

bng #33
└─▶ listbox #13  (inlet 0: Liste)

bng #34
└─▶ symbolatom #4  (inlet 0: Symbol)

msg „set“
└─▶ listbox #13  (inlet 0: Liste)

msg „1234“
└─▶ floatatom #0  (inlet 0: Wert)

msg „set 4532“
└─▶ floatatom #0  (inlet 0: Wert)
```

## Objekte

- `5 0 0 0 - - - 0` ×8
- `10 0 0 0 - - - 0` ×7
- `15 0 0 0 - - - 0` ×2
- `set hi`
- `symbol hello\ world`
- `1 0 0 0 - - - 0`
- `0 0 0 0 - - - 0` ×3
- `1` ×2
- `-1.2345e+12` ×2
- `100` ×2
- `-100000`
- `100000`
- `7 0 0 0 - - - 0`
- `tgl 19 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1`
- `0.99999`
- `5 -10 10 0 left-label - - 0`
- `5 -10 10 2 top-label: - - 0`
- `5 -10 10 3 bottom-label: - - 0`
- `5 -10 10 1 right-label - - 0`
- `5 0 0 0 - \$0-number - 0`
- `print` ×3
- `5 0 0 0 - - \$0-number 0`
- `receive \$0-number`
- `send \$0-number`
- `5 -10 10 0 - - - 0`
- `set -100`
- `print number-range` ×2
- `4 0 0 0 - - - 0` ×2
- `expr pow(2 \, 1e+10) \; -pow(2 \, 1e+10)`
- `expr log(-1)`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×6
- `5 0 0 0 \$0-label - - 0`
- `5 0 0 0 label - - 36`
- `symbol a\ long\ symbol` ×2
- `symbol short` ×2
- `symbol a`
- `10 0 0 0 left-label - - 0`
- `10 0 0 1 right-label - - 0`
- `10 0 0 2 top-label - - 0`
- `10 0 0 3 bottom-label - - 0`
- `10 0 0 0 - - \$0-symbol 0`
- `10 0 0 0 - \$0-symbol - 0`
- `send \$0-symbol`
- `receive \$0-symbol`
- `10 0 0 0 \$0-label - - 0`
- `20 0 0 0 label - - 36` ×2
- `20 0 0 0 - - - 0` ×6
- `1 2 3 foo 5`
- `22 0 0 0 - - - 0`
- `list wombat weasel wallaby`
- `set 4 dog 5 6 donkey`
- `list 1 2 3 4 5 6 7 8 9 10 11 12`
- `list 1st\ item 2nd/ item`
- `20 0 0 0 left-label - - 0`
- `20 0 0 2 top-label - - 0`
- `20 0 0 1 right-label - - 0`
- `20 0 0 3 bottom-label - - 0`
- `20 0 0 0 - - \$0-list 0`
- `20 0 0 0 - \$0-list - 0`
- `send \$0-list`
- `receive \$0-list`
- `20 0 0 0 \$0-label - - 0`
- `10 -10 10 0 - - - 0`
- `set -100 100`
- `-100 100`
- `expr pow(2 \, 1e+10) \; -pow(2 \, 1e+10) \; log(-1)`
- `20 -10 10 0 - - - 0`
- `pack f f f`
- `all_guis`
- `cnv 1 1000 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 400 5 empty empty INLET: 8 18 0 13 #202020 #000000 0` ×3
- `cnv 2 400 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0` ×3
- `cnv 2 400 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0` ×3
- `cnv 5 400 5 empty empty empty 8 18 0 13 #202020 #000000 0` ×3
- `print number box`
- `print list box`
- `print symbol box`
- `set`
- `1234`
- `set 4532`

_… 1 weitere Objekt-Typen (siehe .pd.txt)_

