# sliders-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sliders-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sliders-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/sliders-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 366 |
| Verbindungen | 223 |
| Verschachtelungstiefe | 4 |
| Canvas-Ebenen | 24 |

## Beschreibung

Old "compatible" behavior, f 16
New "correct" behavior
forcing clip before input, f 13
Prior to Pd version 0.46 , values sent to IEM GUIs were restricted to the control's own values before passing them through to the output. This behavior changed in 0.46 to allow values outside the range to pass through. You can toggle back and forth between the two behaviors using the messages boxes below. If you want to get this behavior in an up-to-date patch , you can use a "clip" object to restrict the range of numbers. Note this also affects the 'set' message., f 67
(c) musil@iem.kug.ac.at
IEM KUG , Graz , Austria , 2002, f 14
see also:
This object is part of the "iemguis" library , natively included in Pd version 0.34., f 28
COMPATIBILITY NOTE: The behavior changed in Pd 0.46! Check details and how to get it back:, f 33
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
Open subpatches for the conversion from RGB to hexadecimal ------------->, f 38
width
height
The size message sets the object's size and takes width and height values in pixels., f 44
width
height
type
size
DejaVu Sans Mono
Helvetica
Times
x
y
label offset:
The 'label' message sets the label symbol , setting it to "empty" clears it. The 'label_font' message sets font type and size and 'label_pos' sets the x/y coordinates., f 54
init on/off
The 'init' message takes a float and sets to 'init mode' (if different than zero) or 'no init' (if equal to zero - the default value)., f 46
If in 'init mode' , when loading the patch , the objects sends its holding value from when the patch was last saved., f 46
see also:
Therefore , this actually a state saving mechanism and also a "loadbang" feature. But as a savestating mechanism it is limited because it can't work for abstractions. In order to deal with state saving in abstractions you have to rely on the [savestate] object., f 52
The 'send' and 'receive' messages take a symbol to set , respectively , the send and receive symbol. If you set these to "empty" , the symbols are cleared., f 50
The object can have a send and receive symbol , in which cases the inlet/outlet are visually hidden (but still functional in the patch). This way , the object can communicate to [send] and [receive] objects., f 50
Note how you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window., f 50
Feedback protection: iemguis can have the same name for both the send and receive symbols. This works without 'stack overflow' errors because they have feedback protection. See example below., f 50
WARNING:
Feedback protection comes at a cost. You should NOT use inlets/outlets to either send values to or get them from sliders , just rely on the [send] and [receive] objects., f 29
You probably also just want to send it numbers , not configuration changes (like colors). If you need to also use the inlet and/or outlet , DON'T rely on feedback protection!, f 29
The 'steady' message takes a non zero value to set it to "steady on click" mode. A zero value sets it to "jump on click" mode., f 52
jump on click
steady on click (default)
By default , the slider is in "steady on click" mode , where you click and drag from its current position (regardless where you click on). Alternatively , in "jump on click" mode , the value jumps to the position you clicked on the slider and drags from there., f 52
linear
logarithmic
1
1000
The slider's behavior can be linear (default) or logarithmic and you can set this with the 'lin' or 'log' messages , respectively. Check below the difference. In the logarithmic mode , the range can never never touch or cross 0 (both minimum and maximum can be positive or negative)., f 46
The 'log' mode is useful for dealing with things like frequencies in the way we perceive them (which is logarithmic). Below we have a frequency range that is from 110 to 1760 , which covers 4 octaves from A2 to A6. The mid point is A4 (440 hz). You can see then how when the slider reaches the mid point of the slider you have '440' as the mid value between 110 and 1760! You can also use it for a frequency or gain multiplier from 0.5 to 2 where 1 is the mid point (also check it below)., f 53
minimum
maximum
The 'range' message sets the object's range. Note that values sent to the GUI can be outside this range and the values are passed through., f 44
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: width , height , lower and upper range , send/receive symbols , label , label offset and font size., f 49
Loading arguments in properties:
All the parameters from the properties window can be set via messages as well. See examples and more details on each parameter in the subpatches below:, f 39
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
steady <float> - non zero sets to steady , zero sets to jump on click., f 72
float - slider value., f 63
size <float , float> - width and height in pixels., f 77
orientation <float> - non zero sets to vertical , zero sets to horizontal., f 77
- Sliders., f 44
<= click
The slider GUI (Graphical User Interface) sends numbers via clicking and dragging. The values are evenly spread depending on the slider's range and size - use shift-click and drag for fine-tuning by a factor of a hundredth. Incoming floats set the slider's value and are passed through (even if outside the slider's range). The 'set' message only sets the slider value without output. A bang message sends the slider's value., f 70
- [vsl]/[hsl]: Sliders
updated for Pd version 0.53
Vertical
<--
click & drag --> (shift-click for fine tuning). Right click for properties., f 16
Horizontal
Insert it from the Put menu (named as "Vslider" or "Hslider") or its shortcuts for the Vertical and Horizontal versions respectively. Alternatively , create it by typing "vslider" or "vsl" (for vertical) and "hslider" or "hsl" (for horizontal) into an object box. You can change the orientation from vertical to horizontal and vice versa via the orientation message. Also right click for properties to set size , colors , labels and more., f 70
The 'orientation' message changes the object from vertical to horizontal and vice versa. A non zero sets to vertical and zero sets to horizontal.
Using sliders to control the frequency and volume of an oscillator., f 38
DSP on/off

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
└─▶ hsl #7  (inlet 0: Wert)
    └─▶ floatatom #0  (inlet 0: Wert)
        └─▶ print hsl  (inlet 0: beliebige Nachricht)

floatatom #5
└─▶ hsl #7  (inlet 0: Wert)

floatatom #6
└─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ hsl #7  (inlet 0: Wert)

vsl 18 140 0 127 0 0 empty empty empty 0 -9 0 12 #dfdfdf #000000 #000000 0 1
└─▶ floatatom #26  (inlet 0: Wert)
    └─▶ print vsl  (inlet 0: beliebige Nachricht)
```

## Objekte

- `7 0 0 0 - - - 0` ×2
- `set \$1`
- `bng 18 250 50 0 empty empty empty 8 -8 0 10 #dfdfdf #000000 #000000`
- `5 0 0 0 - - - 0` ×12
- `\; pd compatibility 0.45`
- `\; pd compatibility 0.46`
- `hsl 128 18 0 127 0 0 empty empty empty 0 -9 0 10 #dfdfdf #000000 #000000 0 1` ×4
- `100` ×2
- `-100` ×2
- `clip 0 127`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `set -13.7`
- `print hsl`
- `hsl 128 18 0 127 0 0 empty empty Slider 73 -11 0 14 #dcdcdc #000000 #ff0400 0 1`
- `hsl 128 18 0 127 0 0 empty empty empty -2 -8 0 10 #fcfcfc #000000 #000000 0 1` ×2
- `4 0 1000 0 - - - 0`
- `t b f` ×22
- `5 0 500 0 - - - 0`
- `pos \$1 \$2`
- `delta 1 0`
- `delta -1 0`
- `delta 0 1`
- `delta 0 -1`
- `delta 1 1`
- `delta -1 -1`
- `pack 265 350`
- `hsl 128 18 0 127 0 0 empty empty empty -2 -8 0 10 #dfdfdf #000000 #000000 0 1`
- `3 0 29 0 - - - 0` ×3
- `color \$1 \$2 \$3` ×3
- `pack 0 22 22, f 20`
- `9 0 0 0 - - - 0` ×5
- `t b s` ×2
- `loadbang` ×6
- `pack symbol symbol symbol` ×2
- `list #ffffff #000000 #000000, f 7`
- `hsl 128 18 0 127 0 0 empty empty Label 33 -13 0 20 #ffffff #000000 #000000 0 1` ×2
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
- `4 50 300 0 - - - 0`
- `5 10 100 0 - - - 0`
- `size \$1 \$2` ×2
- `pack 128 18` ×2
- `4 25 100 0 - - - 0`
- `5 10 400 0 - - - 0`
- `vsl 19 162 0 127 0 0 empty empty empty 0 -9 0 12 #dfdfdf #000000 #000000 0 1`
- `hsl 162 19 0 127 0 0 empty empty empty -2 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `label \$1`
- `4 0 3 0 - - - 0`
- `5 5 50 0 - - - 0`
- `label_font \$1 \$2`
- `vradio 19 1 0 3 empty empty empty 0 -8 0 10 #dfdfdf #000000 #000000 0`
- `symbol empty`
- `4 -150 200 0 - - - 0`
- `5 -150 150 0 - - - 0`
- `label_pos \$1 \$2`
- `symbol label`
- `hsl 128 18 0 127 0 1 empty empty label 135 10 0 20 #dfdfdf #000000 #000000 1700 1`
- `symbol my\ label`
- `pack 0 20, f 11`
- `pack 135 10`
- `init \$1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×2
- `hsl 128 18 0 127 0 1 empty empty empty 0 -9 0 10 #dfdfdf #000000 #000000 1700 1` ×2
- `print hsl-init`

_… 48 weitere Objekt-Typen (siehe .pd.txt)_

