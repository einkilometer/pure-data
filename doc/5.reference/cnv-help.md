# cnv-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cnv-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cnv-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cnv-help.pd.txt#L1>

_336 Objekte · 192 Verbindungen · Tiefe 4 · 22 Canvas-Ebene(n)_

## Beschreibung

label
presets
label
background
background
RGB in hexadecimal
Set RGB values in the sliders
label
background
label
background
Old "compatible" behavior, f 16
New "correct" behavior
Since Pd version 0.47 , you cannot use the color message with only 2 values , as the 2nd value just gets ignored. You need to have 3 values where the third sets the label color., f 46
You can use the "pd compatibility" message to get the old behavior back., f 46
Note that this is valid for all ways of using the color message (including the new way of using hexadecimal notation introduced in Pd 0.47) , but in this example we're just using the "presets" option for convenience., f 46
When the compatibility is set to 0.47 or higher , the example below to the right doesn't work to set the label color., f 48
Until Pd version 0.46 , you could have a color message with only two values , where the second value would set the label color. You could also have 3 values , where the 2nd value was ignored and the 3rd value would set the color., f 46
<= Pd 0.46 way
COMPATIBILITY NOTE: The behavior changed in Pd 0.47! Check details and how to get it back:, f 23
label
Set RGB values in the sliders
background
Open subpatches for the conversion ====>, f 20
The RGB color scheme can also be encoded , for backwards compatibility , as negative inetegers. For "R" (red) , "G" (green) & "B" (blue) values from 0 to 255 , the conversion formula is ; float = -(R * 65536 + G * 256 + B + 1)., f 47
open subpatch below for the old way of encoding RGB values., f 20
See also:
The 'color' message takes a list of three values , but only the first and the third are valid and set , respectively , background and label colors (as there's no "front" color , the 2nd value is ignored)., f 76
Integers from 0 to 29 represent the 30 preset colors found in the properties window , values above are wrapped. Negative integers were used to encode RGB values (and that still works for backwards compatibility). But since Pd 0.47-0 , you can set colors with hexadecimal RGB symbol values , which are followed by "#"., f 76
Open subpatches for the conversion from RGB to hexadecimal ------------->, f 38
size
The size message sets the object's size (not to be confused with the size of the visible rectangle). This is the actual object's area , which is the selectable square area that gets highlighted with a light blue outline when you select it (as usual with any other object in Pd)., f 52
Below , the visible rectangular size is a square of 18 pixels. Increase the size of the object and note that the object's size is also visible if it is larger than the visible rectangle. The benefit from having a small object size is that canvases are usually used in the background of something else and this prevents you from right clicking on it when you want to interact with an object in front., f 52
type
size
DejaVu Sans Mono
Helvetica
Times
x
y
label offset:
The 'label' message sets the label symbol , setting it to "empty" clears it. The 'label_font' message sets font type and size and 'label_pos' sets the x/y coordinates., f 64
The object can have a send and receive symbol. Since it has no inlet or outlet , this is the only way it can receive and send messages., f 50
The 'send' and 'receive' messages take a symbol to set , respectively , the send and receive symbol. If you set these to "empty" , the symbols are cleared (and can only be inserted back in the properties window)., f 50
Note you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window. Also note that like other iemguis , we have feedback protection in the case both send and receive symbols are the same - though it is not that pertinent in this case., f 59
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: size , visible size , send/receive symbols , label , label offset and font size., f 49
Loading arguments in properties:
horizontal
vertical
The 'vis_size' message sets the visible rectangle size. It takes two values that set , respectively , horizontal and vertical sizes in pixels., f 49
All the parameters from the properties window can be set via messages as well. See examples and more details on each parameter in the subpatches below:, f 39
(c) musil@iem.kug.ac.at
IEM KUG , Graz , Austria , 2002, f 14
see also:
This object is part of the "iemguis" library , natively included in Pd version 0.34., f 28
updated for Pd version 0.51
x
y
The list is output only if either of the values has changed, f 23
x
y
In this example , we drag canvases in a subpatch and get their position at a rate from a metro object (below to the right). The values are then received below to the left., f 52
Open the subpatch below ([pd room]) and move the "K1" and "K2" canvases. Note that the subpatch needs to be in edit mode so the objects can be selected and dragged. Hence , click to open it and then get into the edit mode to move them., f 52
The list is output only if either of the values has changed, f 23
click -->
click to start getting position -->
x-position
y-position
increase x by 1
decrease x by 1
increase y by 1
decrease y by 1
increase both by 1
decrease both by -1
The 'delta' message changes the position of the object by a difference amount. It takes a list of x/y delta in pixels., f 40
The 'pos' message takes a list of x/y coordinates in pixels and sets the objects's position., f 36
x-position
y-position
You can also set and change the position of the object in the patch. Moreover , you can get the object's position., f 36
The 'get_pos' message makes the object send its position., f 40
<= get position
receive position:
set position =>
Right click ===> for properties., f 16
Right click for properties (to set size , colors , labels , etc). Note you need to right click on the selectable area (on the top left corner). When the object is selected , this area is highlighted as light blue., f 71
Here we're using a canvas to display a symbol by using it to set the label., f 43
The file name is set with a [makefilename] object below and you can click and drag on the number box to set the file name., f 43
<-- click and drag
Insert it from the Put menu (named as "Canvas") or its shortcut. Alternatively , create it by typing "my_canvas" or "cnv" into an object box. This object has no inlet or outlet , so it can only communicate via send and receive symbols set via the properties window., f 71
- [cnv]/[my_canvas]: GUI Canvas
size <float> - sets the size of selectable square., f 70
vis_size <float , float> - sets canvas' horizontal/vertical size., f 81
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
get_pos - gets objects' position (sent to a receive name)., f 65
NONE (input/output is via send/receive names).
- GUI Canvas.
list - <x , y> position when receiving a 'get_pos' message.
<= click
The canvas object is a simple GUI (Graphical User Interface) used as a background and/or to display a symbol. It can also send its position when queried., f 51

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text
(keine Quellen mit ausgehenden Kanten gefunden)
```

