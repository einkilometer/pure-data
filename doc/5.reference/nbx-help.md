# nbx-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/nbx-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/nbx-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/nbx-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 330 |
| Verbindungen | 194 |
| Verschachtelungstiefe | 4 |
| Canvas-Ebenen | 22 |

## Beschreibung

(c) musil@iem.kug.ac.at
IEM KUG , Graz , Austria , 2002, f 14
see also:
This object is part of the "iemguis" library , natively included in Pd version 0.34., f 28
Insert it from the Put menu (named as "Number2") or its shortcut. Alternatively , create it by typing "my_numbox" or "nbx" into an object box. Right click for properties (to set size , colors , labels , etc)., f 71
x-position
y-position
increase x by 1
decrease x by 1
increase y by 1
decrease y by 1
increase both by 1
decrease both by -1
The 'delta' message changes the position of the object by a difference amount. It takes a list of x/y delta in pixels., f 40
The 'pos' message takes a list of x/y coordinates in pixels and sets the objects's position., f 33
You can also set and change the position of the object in the patch. Check below:, f 41
front
label
presets
background
RGB in hexadecimal
The 'color' message takes a list of three values to set background , front and label colors , respectively. Integers from 0 to 29 represent the 30 preset colors found in the properties window , values above are wrapped., f 77
Negative integers were used to encode RGB values (and that still works for backwards compatibility). But since Pd 0.47-0 , you can set colors with hexadecimal RGB symbol values , which are followed by "#"., f 77
Set RGB values in the sliders
Open subpatches for the conversion from RGB to hexadecimal ============>, f 38
label
front
background
label
Set RGB values in the sliders
background
front
Open subpatches for the conversion ====>, f 20
The RGB color scheme can also be encoded , for backwards compatibility , as negative inetegers. For "R" (red) , "G" (green) & "B" (blue) values from 0 to 255 , the conversion formula is ; float = -(R * 65536 + G * 256 + B + 1)., f 47
open subpatch below for the old way of encoding RGB values., f 20
See also:
height
digits
The size message sets the object's size and takes number of characters and height values (in number of pixels). The number of characters affect the box width , but note that the box's width also depends on the height parameter , as well as the font type and font size., f 51
The init message takes a float and sets to init (if different than zero) or no init (if equal to zero - the default value)., f 46
init on/off
If in 'init mode' , when loading the patch , the objects sends its holding value from when the patch was last saved., f 46
see also:
Therefore , this actually a state saving mechanism and also a "loadbang" feature. But as a savestating mechanism it is limited because it can't work for abstractions. In order to deal with state saving in abstractions you have to rely on the [savestate] object., f 52
The 'send' and 'receive' messages take a symbol to set , respectively , the send and receive symbol. If you set these to "empty" , the symbols are cleared., f 50
The object can have a send and receive symbol , in which cases the inlet/outlet are visually hidden (but still functional in the patch). This way , the object can communicate to [send] and [receive] objects., f 50
Note how you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window., f 53
Note how you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window., f 50
Feedback protection: iemguis can have the same name for both the send and receive symbols. This works without 'stack overflow' errors because they have feedback protection. See example below., f 50
WARNING:
You probably also just want to send it numbers , not configuration changes (like colors). If you need to also use the inlet and/or outlet , DON'T rely on feedback protection!, f 29
Feedback protection comes at a cost. You should NOT use inlets/outlets to either send values to or get them from number boxes , just rely on the [send] and [receive] objects., f 29
All the parameters from the properties window can be set via messages as well. See examples in the subpatches below:, f 39
linear
logarithmic
The "log height" parameter defines the vertical range , in pixels , that corresponds to the number box's range for when you're scrolling through the values while in logarithmic mode., f 50
The number box's behavior can be linear (default) or logarithmic and you can set this with the 'lin' or 'log' messages , respectively. Check below the difference. In the logarithmic mode , the range can never never touch or cross 0 (both minimum and maximum can be positive or negative)., f 50
The 'log' mode is useful for dealing with things like frequencies in the way we perceive them (which is logarithmic). Below we have a frequency range that is from 110 to 1760 , which covers 4 octaves from A2 to A6. The mid point is A4 (440 hz)., f 53
see also:
Check also the help file of sliders , where this becomes more evident visually. You'll see how when the slider reaches the mid point of the slider you have '440' as the mid value between 110 and 1760!, f 53
You can also use log mode for a frequency or gain multiplier from 0.5 to 2 where 1 is the mid point (also check it below)., f 53
log range from 110 to 1760
log range from 0.5 to 2
minimum
maximum
The 'range' message sets the object's range. Note that values sent to the GUI or typed in it are clipped to this range (unlike atom number boxes)., f 44
type
size
DejaVu Sans Mono
Helvetica
Times
x
y
label offset:
The 'label' message sets the label symbol , setting it to "empty" clears it. The 'label_font' message sets font type and size and 'label_pos' sets the x/y coordinates., f 54
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: width , height , lower and upper range , log height , send/receive symbols , label , label offset and font size., f 49
Loading arguments in properties:
- [my_numbox]/[nbx] - Number box
label <symbol> - sets label symbol., f 72
label_font <float , float> -
label_pos <float , float> -
sets label position., f 55
send <symbol> - sets send symbol., f 71
receive <symbol> - sets receive symbol., f 75
color <list> -
first element sets background color and third sets font color (either floats or symbols in hexadecimal format).
sets font type <0: DejaVu Sans Mono , 1: Helvetica , 2: Times> and font size., f 50
pos <float , float> - sets position in the patch canvas., f 76
delta <float , float> -
changes the position by a x/y delta in pixels., f 55
float - set and output number., f 63
init <float> - non zero sets to init mode., f 70
range <float , float> - sets minimum and maximum range., f 78
lin - sets mode to linear., f 61
log - sets mode to logarithmic., f 61
- [my_numbox]/[nbx] - Number box
size <float> - sets the GUI size., f 70
log_height <float> - sets vertical range in pixels for the log mode., f 76
float - number box value., f 63
<= click
Old "compatible" behavior, f 16
New "correct" behavior
forcing clip before input, f 13
ATTENTION: As of Pd 0.52 , the plan is to stop supporting this object in favor of the atom number box , which now also offers different sizes. More similar functionalities will be implemented in the atom number box and eventually [nbx] will be deprecated and removed from the Put Menu (but kept around)., f 68
Prior to Pd version 0.52 , values sent to [nbx] were restricted to the control's own values before passing them through to the output. This behavior changed in 0.46 for all IEMGUIs but only now in[nbx] to allow values outside the range to pass through. You can toggle back and forth between the two behaviors using the messages boxes below. If you want to get this behavior in an up-to-date patch , you can use a "clip" object to restrict the range of numbers. Note this also affects the 'set' message., f 67
click & drag --> (shift-click for fine tuning). Right click for properties., f 16
The number box is a GUI (Graphical User Interface) that sends numbers. Click on it and drag to output values or type new values. Incoming floats set the number box's value and are passed through. The 'set' message only sets the value without output. A bang message sends the number box's value., f 71
ATTENTION: COMPATIBILITY NOTE AND FUTURE SUPPORT: The behavior changed in Pd 0.53! Check details and more info on future plans for this object, f 49
Using a number box to set an oscillator's frequency., f 26
Clicking on the object activates it (indicated via a thicker border). Clicking outside the box deactivates it. When active , you can hit enter to output the current value and this can be done multiple times. You can also type new values (using backspace to correct typing is allowed) and hit enter to validate and output them. You can cancel the typing action by reclicking on the object (to keep it activated) or outside it (to deactivate it)., f 71
updated for Pd version 0.57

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

bng
└─▶ nbx  (inlet 0: Wert)
    └─▶ floatatom #0  (inlet 0: Wert)
        └─▶ print nbx  (inlet 0: beliebige Nachricht)

floatatom #4
└─▶ nbx  (inlet 0: Wert)

floatatom #5
└─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ nbx  (inlet 0: Wert)
```

## Objekte

- `7 0 0 0 - - - 0`
- `set \$1`
- `bng 19 250 50 0 empty empty empty 8 -8 0 10 #dfdfdf #000000 #000000`
- `print nbx`
- `5 0 0 0 - - - 0` ×10
- `nbx 5 18 -100 100 0 0 empty empty Number\ box 80 10 0 14 #dcdcdc #000000 #740000 0 256`
- `nbx 5 18 -1e+37 1e+37 0 0 empty empty empty 0 -8 0 12 #fcfcfc #000000 #000000 0 256` ×2
- `4 0 1000 0 - - - 0`
- `t b f` ×21
- `5 0 500 0 - - - 0`
- `pos \$1 \$2`
- `delta 1 0`
- `delta -1 0`
- `delta 0 1`
- `delta 0 -1`
- `delta 1 1`
- `delta -1 -1`
- `nbx 5 18 -1e+37 1e+37 0 0 empty empty empty 0 -8 0 12 #dfdfdf #000000 #000000 0 256` ×4
- `pack 265 350`
- `3 0 29 0 - - - 0` ×3
- `color \$1 \$2 \$3` ×3
- `pack 0 22 22, f 20`
- `9 0 0 0 - - - 0` ×3
- `t b s` ×2
- `loadbang` ×6
- `pack symbol symbol symbol` ×2
- `list #ffffff #000000 #000000, f 7`
- `nbx 5 24 0 127 0 0 empty empty Label 33 -13 0 20 #ffffff #000000 #000000 0 10` ×2
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #0800fc #fcfcfc #000000 0 1` ×6
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #00fc00 #000000 #000000 0 1` ×6
- `pack s s s` ×2
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #fc0000 #000000 #000000 0 1` ×6
- `makefilename %02x` ×9
- `outlet` ×7
- `symbol #\$1\$2\$3` ×3
- `0` ×2
- `set 255` ×2
- `route set`
- `expr -($f1 * 65536 + $f2 * 256 + $f3 + 1)` ×3
- `255 255 255`
- `color -1.67772e+07 -1 -1`
- `inlet` ×3
- `pack float -1 -1, f 24`
- `list prepend set`
- `list trim`
- `t b a`
- `4 1 20 0 - - - 0`
- `4 10 150 0 - - - 0`
- `size \$1 \$2`
- `pack 5 18, f 11`
- `init \$1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `print nbx-init`
- `savestate`
- `receive empty`
- `send empty`
- `receive \\\$0-nbx_rcv`
- `send \\\$0-nbx_snd`
- `s \$0-nbx_rcv`
- `r \$0-nbx_snd`
- `nbx 5 18 -1e+37 1e+37 0 0 \$0-nbx \$0-nbx empty 0 -8 0 12 #dfdfdf #000000 #000000 0 256`
- `r \$0-nbx`
- `s \$0-nbx`
- `lin`
- `log`
- `nbx 5 22 20 20000 1 0 empty empty empty 0 -8 0 14 #dfdfdf #000000 #000000 0 256`
- `log_height \$1`
- `5 32 512 0 - - - 0`
- `nbx 7 22 110 1760 1 0 empty empty empty 0 -8 0 14 #dfdfdf #000000 #000000 0 256`
- `nbx 7 22 0.5 2 1 0 empty empty empty 0 -8 0 14 #dfdfdf #000000 #000000 0 256`
- `hsl 162 19 0 127 0 0 empty empty empty -2 -10 0 12 #fcfcfc #000000 #000000 0 1`
- `4 -127 0 0 - - - 0`
- `5 0 127 0 - - - 0`
- `range \$1 \$2`
- `pack 0 127, f 11`
- `nbx 5 18 0 127 0 0 empty empty empty 0 -8 0 12 #dfdfdf #000000 #000000 0 256`
- `label \$1`
- `4 0 3 0 - - - 0`
- `5 5 50 0 - - - 0`
- `label_font \$1 \$2`

_… 28 weitere Objekt-Typen (siehe .pd.txt)_

