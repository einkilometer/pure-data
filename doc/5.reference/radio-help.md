# radio-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/radio-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/radio-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/radio-help.pd.txt#L1>

_338 Objekte · 211 Verbindungen · Tiefe 4 · 23 Canvas-Ebene(n)_

## Beschreibung

Old "compatible" behavior, f 16
Mew "correct" behavior
Prior to Pd version 0.46 , values sent to IEM GUIs were restricted to the control's own values before passing them through to the output. This behavior is changed in 0.46 to allow any number through. You can toggle back and forth between the two behaviors using the messages boxes below. If you want to get the behavior in an up-to-date patch , you can use "int" and "clip" objects to quantize and restrict the range of numbers. Note this also affects the "set" message.
(c) musil@iem.kug.ac.at
IEM KUG , Graz , Austria , 2002, f 14
see also:
This object is part of the "iemguis" library , natively included in Pd version 0.34., f 28
Right click for properties., f 15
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
size
The size message sets the object's cell size. The value represents the width in pixels for each side of the square., f 39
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
Note how you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window., f 45
Feedback protection: iemguis can have the same name for both the send and receive symbols. This works without 'stack overflow' errors because they have feedback protection. See example below., f 44
WARNING:
You probably also just want to send it numbers , not configuration changes (like colors). If you need to also use the inlet and/or outlet , DON'T rely on feedback protection!, f 29
Feedback protection comes at a cost. You should NOT use inlets/outlets to either send values to or get them from radio buttons , just rely on the [send] and [receive] objects., f 29
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: width , height , lower and upper range , send/receive symbols , label , label offset and font size., f 49
Loading arguments in properties:
All the parameters from the properties window can be set via messages as well. See examples and more details on each parameter in the subpatches below:, f 39
You can set the number of cells with the 'number' message, f 31
Insert it from the Put menu (named as "hradio") or its shortcut. Alternatively , create it by typing "hradio" into an object box. Right click for properties (to set size , colors , labels , etc)., f 79
COMPATIBILITY NOTE: The behavior changed in Pd 0.46! Check details and how to get it back:, f 33
Here's an example on how to use this object to control different toggle switches. Whenever there's a new value , it first turns the previous toggle off before turning the new one on., f 29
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
size <float> - sets the cell size in pixels., f 70
number <float> - sets number of cells., f 72
init <float> - non zero sets to init mode., f 70
float - cell number (indexed from 0)., f 63
orientation <float> - non zero sets to vertical , zero sets to horizontal., f 77
- Radio Buttons
<= click
updated for Pd version 0.53
horizontal
the cells.
<-- click on -->
The difference is that this version outputs a list with the cell number and its state (1 for on , 0 for off). Whenever a new value is selected , it first sends a list with the last selected value followed by 0 to indicate it's now off. You can use this to feed a route object and connect to toggles. You can check the parent patch for the [pd switch-example] which implements the same feature with the new version., f 66
default behavior
In this version you have special messages to change the behaviour. Setting it to "single change" makes it behave more like the new [vradio] object , where it doesn't turn off the last selected value before sending the new one - but it still sends a list with the cell number and 'on' value., f 51
<-- [vdl] (deprecated)
<-- [hdl] (deprecated)
If created as [hdl] (for horizontal) or as [vdl] (for vertical) , you get an old version of this object. This has been deprecated in Pd 0.36 , which now loads a new version from the Put Menu , but this version is kept for backwards compatibility in the unlikely event some very old patch uses it (but please , don't use this!), f 66
- [hradio]/[vradio]: Radio Buttons
The radio button is a GUI (Graphical User Interface) that sends numbers. Click on its cells to output corresponding values. Incoming floats set the value and are passed through (even if outside the range). The 'set' message only sets the value without output. A bang message sends the internal value., f 79
Insert it from the Put menu (named as "Vradio" or "Hradio") or its shortcuts for the Vertical and Horizontal versions respectively. Alternatively , create it by typing "vradio" or "hradio" (for vertical) and "hslider"(for horizontal) into an object box. You can change the orientation from vertical to horizontal and vice versa via the orientation message. Also right click for properties to set size , colors , labels and more., f 79
The 'orientation' message changes the object from vertical to horizontal and vice versa. A non zero sets to vertical and zero sets to horizontal.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng
└─▶ hradio 20 1 0 6 empty empty Radio 65 -10 0 15 #b8b8b8 #0400ff #780000 0  (inlet 0: Wert)
    └─▶ floatatom #1  (inlet 0: Wert)
        └─▶ print hradio  (inlet 0: beliebige Nachricht)

floatatom [0–9]
└─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ hradio 20 1 0 6 empty empty Radio 65 -10 0 15 #b8b8b8 #0400ff #780000 0  (inlet 0: Wert)

floatatom [-10–10]
└─▶ hradio 20 1 0 6 empty empty Radio 65 -10 0 15 #b8b8b8 #0400ff #780000 0  (inlet 0: Wert)

vradio
└─▶ floatatom #26  (inlet 0: Wert)
    └─▶ print vradio  (inlet 0: beliebige Nachricht)
```

