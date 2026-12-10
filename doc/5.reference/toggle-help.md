# toggle-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/toggle-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/toggle-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/toggle-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 312 |
| Verbindungen | 199 |
| Verschachtelungstiefe | 4 |
| Canvas-Ebenen | 21 |

## Beschreibung

Old "compatible" behavior, f 16
Mew "correct" behavior
You can get the old behavior globally by sending Pd a compatibility message as below:, f 60
Pressing the toggle , if it is in "off" state , resets it to its "value" which is normally one. Prior to Pd version 0.46 , the value itself was changed if non-zero numbers were sent to the toggle. Now they pass through but don't change the nonzero value anymore , which may still be changed explicitly with a "nonzero" message. The behavior change also affects the set message , because it also used to change the nonzero value.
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
Open subpatches for the conversion from RGB to hexadecimal ============>, f 38
label
Set RGB values in the sliders
background
front
Open subpatches for the conversion ====>, f 20
The RGB color scheme can also be encoded , for backwards compatibility , as negative inetegers. For "R" (red) , "G" (green) & "B" (blue) values from 0 to 255 , the conversion formula is ; float = -(R * 65536 + G * 256 + B + 1)., f 47
open subpatch below for the old way of encoding RGB values., f 20
Negative integers were used to encode RGB values (and that still works for backwards compatibility). But since Pd 0.47-0 , you can set colors with hexadecimal RGB symbol values , which are followed by "#" , check it below., f 77
See also:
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
The 'init' message takes a float and sets to 'init mode' (if different than zero) or 'no init' (if equal to zero - the default value)., f 45
If in 'init mode' , when loading the patch , the objects sends its holding value from when the patch was last saved., f 45
see also:
Therefore , this actually a state saving mechanism and also a "loadbang" feature. But as a savestating mechanism it is limited because it can't work for abstractions. In order to deal with state saving in abstractions you have to rely on the [savestate] object., f 52
The 'send' and 'receive' messages take a symbol to set , respectively , the send and receive symbol. If you set these to "empty" , the symbols are cleared., f 50
The object can have a send and receive symbol , in which cases the inlet/outlet are visually hidden (but still functional in the patch). This way , the object can communicate to [send] and [receive] objects., f 50
Note how you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window., f 50
Feedback protection: iemguis can have the same name for both the send and receive symbols. This works without 'stack overflow' errors because they have feedback protection. See example below., f 50
WARNING:
You probably also just want to send it numbers , not configuration changes (like colors). If you need to also use the inlet and/or outlet , DON'T rely on feedback protection!, f 29
Feedback protection comes at a cost. You should NOT use inlets/outlets to either send values to or get them from toggles , just rely on the [send] and [receive] objects., f 29
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: size , nonzero value , send/receive symbols , label , label offset and font size., f 49
Loading arguments in properties:, f 17
All the parameters from the properties window can be set via messages as well. See examples and more details on each parameter in the subpatches below:, f 39
The 'nonzero' message sets the non zero value of the toggle , which is the value it outputs when it's on., f 27
Note that negative values are also possible., f 27
- [toggle]/[tgl]: Toggle Button
change state without output, f 14
change state, f 6
(c) musil@iem.kug.ac.at
IEM KUG , Graz , Austria , 2002, f 14
see also:
This object is part of the "iemguis" library , natively included in Pd version 0.34., f 28
updated for Pd version 0.51
Insert it from the Put menu (named as "Toggle") or its shortcut. Alternatively , create it by typing "toggle" or "tgl" into an object box. Right click for properties (to set size , colors , labels , etc)., f 67
Using toggle to alternate between two bangs., f 17
Many objects take a non zero value to turn something on , and then zero value to turn it off. For instance , "metro" and "spigot"., f 35
The toggle button is a GUI (Graphical User Interface) object that outputs number values alternating between 0 (when off) and a non zero value when on (default 1). It changes its state via clicks and also when receiving bang messages. Floats are passed through and the object changes its state when alternating between zero and nonzero values. A set message changes the state without output., f 67
COMPATIBILITY NOTE: as of Pd 0.46 , sending numbers through a toggle no longer resets the "nonzero" value. See how to get the old behavior back:, f 26
size <float> - set size in pixels., f 65
init <float> - non zero sets to init mode., f 56
label <symbol> - set label., f 67
receive <symbol> - set receive symbol name., f 60
send <symbol> - set send symbol name., f 57
label_font <f , f> -
set label type <0: DejaVu Sans Mono , 1: Helvetica , 2: Times> and font size., f 50
label_pos <f , f> - set label's x/y position., f 69
color <list> -
set colors of background , front and label. Symbols for hexadecimal values or floats for presets., f 50
- [toggle]/[tgl]: Toggle Button.
float - values pass through (non zero activates toggle)., f 58
bang - changes toggle's state., f 57
float -
zero and non-zero value depending on state.
nonzero <float> - set non-zero value (default 1).
set <float> - zero sets to off , non-zero sets to on (no output)., f 64
click =>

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
└─▶ tgl „Big“  (inlet 0: 0/1)
    └─▶ floatatom #3  (inlet 0: Wert)
        └─▶ print tgl  (inlet 0: beliebige Nachricht)

msg „set 0“
└─▶ tgl „Big“  (inlet 0: 0/1)

msg „1“
└─▶ floatatom #17  (inlet 0: Wert)
    └─▶ tgl „Big“  (inlet 0: 0/1)

msg „0“
└─▶ floatatom #17  (inlet 0: Wert)

msg „set 14“
└─▶ tgl „Big“  (inlet 0: 0/1)
```

## Objekte

- `bng 18 250 50 0 empty empty empty 8 -8 0 10 #dfdfdf #000000 #000000`
- `tgl 55 0 empty empty Big\ Toggle 63 26 2 16 #dcdcdc #b40000 #ff0400 0 1`
- `5 0 0 0 - - - 0` ×7
- `\; pd compatibility 0.45`
- `\; pd compatibility 0.46`
- `tgl 30 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1.23`
- `nonzero \$1` ×2
- `set 1.23`
- `set 0` ×2
- `4 0 0 0 - - - 0` ×2
- `tgl 18 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1` ×2
- `4 0 1000 0 - - - 0`
- `t b f` ×19
- `5 0 500 0 - - - 0`
- `pos \$1 \$2`
- `delta 1 0`
- `delta -1 0`
- `delta 0 1`
- `delta 0 -1`
- `delta 1 1`
- `delta -1 -1`
- `pack 265 350`
- `tgl 30 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1`
- `3 0 29 0 - - - 0` ×3
- `color \$1 \$2 \$3` ×3
- `pack 0 22 22, f 20`
- `9 0 0 0 - - - 0` ×3
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #0800fc #fcfcfc #000000 0 1` ×6
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #00fc00 #000000 #000000 0 1` ×6
- `pack s s s` ×2
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #fc0000 #000000 #000000 0 1` ×6
- `makefilename %02x` ×9
- `outlet` ×7
- `symbol #\$1\$2\$3` ×3
- `loadbang` ×8
- `0` ×5
- `set 255` ×2
- `route set`
- `pack symbol symbol symbol` ×2
- `t b s` ×2
- `list #ffffff #000000 #000000, f 7`
- `metro 500` ×3
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×2
- `expr -($f1 * 65536 + $f2 * 256 + $f3 + 1)` ×3
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1`
- `255 255 255`
- `color -1.67772e+07 -1 -1`
- `inlet` ×3
- `pack float -1 -1, f 24`
- `list prepend set`
- `list trim`
- `t b a`
- `tgl 50 0 empty empty Label 55 24 0 25 #ffffff #000000 #000000 0 1` ×2
- `3 8 100 0 - - - 0`
- `size \$1`
- `tgl 18 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×2
- `label \$1`
- `4 0 3 0 - - - 0`
- `5 5 50 0 - - - 0`
- `label_font \$1 \$2`
- `vradio 19 1 0 3 empty empty empty 0 -8 0 10 #dfdfdf #000000 #000000 0`
- `symbol empty`
- `4 -200 100 0 - - - 0`
- `5 -150 150 0 - - - 0`
- `label_pos \$1 \$2`
- `pack 17 7, f 11`
- `symbol label`
- `symbol my\ label`
- `tgl 40 0 empty empty label 45 20 0 20 #dfdfdf #000000 #000000 0 1`
- `pack 0 20, f 11`
- `init \$1`
- `tgl 50 1 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 1 1`
- `print tgl-init`
- `savestate`
- `receive empty`
- `send empty`
- `1` ×3
- `s \$0-tgl_rcv`
- `r \$0-tgl_snd`
- `tgl 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`

_… 26 weitere Objekt-Typen (siehe .pd.txt)_

