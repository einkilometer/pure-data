# bng-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bng-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bng-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/bng-help.pd.txt#L1>

_298 Objekte · 192 Verbindungen · Tiefe 4 · 20 Canvas-Ebene(n)_

## Beschreibung

reset
Here's an example on how to make a patch that only sends a bang once until it is reset again., f 41
(c) musil@iem.kug.ac.at
IEM KUG , Graz , Austria , 2002, f 14
received messages activate the bang, f 17
see also:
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
label
front
background
background
RGB in hexadecimal
The 'color' message takes a list of three values to set background , front and label colors , respectively. Integers from 0 to 29 represent the 30 preset colors found in the properties window , values above are wrapped., f 77
Set RGB values in the sliders
label
Set RGB values in the sliders
background
front
Open subpatches for the conversion ====>, f 20
The RGB color scheme can also be encoded , for backwards compatibility , as negative inetegers. For "R" (red) , "G" (green) & "B" (blue) values from 0 to 255 , the conversion formula is ; float = -(R * 65536 + G * 256 + B + 1)., f 47
open subpatch below for the old way of encoding RGB values., f 20
Negative integers were used to encode RGB values (and that still works for backwards compatibility). But since Pd 0.47-0 , you can set colors with hexadecimal RGB symbol values , which are followed by "#" , check it below., f 77
See also:
Open subpatches for the conversion from RGB to hexadecimal ------------->, f 38
size
The size message sets the object's size. The value represents the width in pixels for each side of the square., f 35
type
size
DejaVu Sans Mono
Helvetica
Times
x
y
label offset:
The 'label' message sets the label symbol , setting it to "empty" clears it. The 'label_font' message sets font type and font size , while 'label_pos' sets the x/y coordinates.
The 'init' message takes a float and sets to 'init mode' (if different than zero) or 'no init' (if equal to zero - the default value)., f 48
When in 'init mode' , the bang GUI is activated when loading the patch , in the same way as a loadbang object., f 48
see also:
The init message is actually a state saving mechanism for most iemguis , but that is not pertinent in this case., f 44
minimum
maximum
The bang button flashes to indicate is has been activated. The 'flashtime' message controls the time the button flashes and takes a list that sets the "minimum" and "maximum" flash time in ms., f 59
The minimum time needs to be smaller than or equal to the maximum time. The actual flash time varies depending on the rate the bang is being activated. If the time from the last time it was activated is shorter than twice the maximum time , then the flash time is half the period since it was last activated - unless this is shorter than the minimum time.
If a bang is activated in a higher rate than it can flash (the minimum time) , the button reactivates before finishing the flash , prolonging the flash time. This may look as if the button froze , but the bang messages keep coming out at the correct rate.
click -->
The 'send' and 'receive' messages take a symbol to set , respectively , the send and receive symbol. If you set these to "empty" , the symbols are cleared., f 50
The object can have a send and receive symbol , in which cases the inlet/outlet are visually hidden (but still functional in the patch). This way , the object can communicate to [send] and [receive] objects., f 50
Note how you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window., f 50
Feedback protection: iemguis can have the same name for both the send and receive symbols. This works without 'stack overflow' errors because they have feedback protection. See example below., f 51
WARNING:
Feedback protection comes at a cost. You should NOT use inlets/outlets to either send or get messages , just rely on the [send] and [receive] objects., f 29
You probably also just want to send it bangs , not configuration changes (like colors). If you need to also use the inlet and/or outlet , DON'T rely on feedback protection!, f 29
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: size , flash time , send/receive symbols , label , label offset and font size., f 49
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Loading arguments in properties:, f 17
All the parameters from the properties window can be set via messages as well. See examples and more details on each parameter in the subpatches below:, f 39
The bang button is a GUI (Graphical User Interface) object that sends a bang message when activated via clicks or messages sent to its inlet. Insert it from the Put menu (named as "Bang") or its shortcut. Alternatively , create it by typing "bng" into an object box. Right click for properties (to set size , colors , labels , etc)., f 67
updated for Pd version 0.51
- [bng]: Bang button
- [bng]: Bang button
bang -
when activated via clicks or when receiving messages.
NONE
size <float> - set size in pixels., f 56
flashtime <f , f> - set minimum and maximum flash time in ms.
init <float> - non zero sets to init mode., f 56
label <symbol> - set label., f 67
receive <symbol> - set receive symbol name., f 60
send <symbol> - set send symbol name., f 57
label_font <f , f> -
set label type <0: DejaVu Sans Mono , 1: Helvetica , 2: Times> and font size., f 50
label_pos <f , f> - set label's x/y position., f 71
color <list> -
set colors of background , front and label. Symbols for hexadecimal values or floats for presets., f 52
other messages - float , bang , anything , whatever , activates the bang., f 69
click =>
<-- similar to a bang message
Click to bang --> Right click for properties, f 17
This object is part of the "iemguis" library , natively included in Pd version 0.34, f 28

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „bang“ #0
└─▶ bng „Big-Bang“  (inlet 0: beliebige Nachricht → Bang)
    └─▶ print Big-Bang  (inlet 0: beliebige Nachricht)

floatatom
└─▶ bng „Big-Bang“  (inlet 0: beliebige Nachricht → Bang)

symbolatom
└─▶ bng „Big-Bang“  (inlet 0: beliebige Nachricht → Bang)

msg „foo“
└─▶ bng „Big-Bang“  (inlet 0: beliebige Nachricht → Bang)

msg „bang“ #17
└─▶ print Big-Bang  (inlet 0: beliebige Nachricht)
```

