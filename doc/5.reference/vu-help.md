# vu-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vu-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vu-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/vu-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 308 |
| Verbindungen | 181 |
| Verschachtelungstiefe | 4 |
| Canvas-Ebenen | 20 |

## Beschreibung

Peak
RMS
Peak
RMS
The VU meter object is a GUI (Graphical User Interface) used to display RMS and peak levels in dBFS. The left inlet takes a float to set RMS and the right inlet takes a float to set peak level - these values are output to corresponding outlets., f 49
Insert it from the Put menu (named as "VU Meter") or its shortcut. Alternatively , create it by typing "vu" into an object box., f 49
(c) musil@iem.kug.ac.at
IEM KUG , Graz , Austria , 2002, f 14
see also:
This object is part of the "iemguis" library , natively included in Pd version 0.34., f 28
updated for Pd version 0.51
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
label
presets
background
RGB in hexadecimal
Set RGB values in the sliders
Open subpatches for the conversion from RGB to hexadecimal ============>, f 38
label
background
open subpatch below for the old way of encoding RGB values., f 20
See also:
The 'color' message takes a list of three values , but only the first and the third are valid and set , respectively , background and label colors (as there's no "front" color , the 2nd value is ignored)., f 76
Integers from 0 to 29 represent the 30 preset colors found in the properties window , values above are wrapped. Negative integers were used to encode RGB values (and that still works for backwards compatibility). But since Pd 0.47-0 , you can set colors with hexadecimal RGB symbol values , which are followed by "#"., f 76
label
Set RGB values in the sliders
Open subpatches for the conversion ====>, f 20
The RGB color scheme can also be encoded , for backwards compatibility , as negative inetegers. FOR R (red) G (green) B (blue) values from o to 255 , the conversion formula is ; float = -(R * 65536 + G * 256 + B + 1)
background
label
background
label
background
Old "compatible" behavior, f 16
New "correct" behavior
Since Pd version 0.47 , you cannot use the color message with only 2 values , as the 2nd value just gets ignored. You need to have 3 values where the third sets the label color., f 46
You can use the "pd compatibility" message to get the old behavior back., f 46
Note that this is valid for all ways of using the color message (including the new way of using hexadecimal notation introduced in Pd 0.47) , but in this example we're just using the "presets" option for convenience., f 46
Until Pd version 0.46 , you could have a color message with only two values , where the second value would set the label color. You could also have 3 values , where the 2nd value was ignored and the 3rd value would set the color., f 46
<= Pd 0.46 way
When the compatibility is set to 0.47 or higher , the example above to the right doesn't work to set the label color., f 22
COMPATIBILITY NOTE: The behavior changed in Pd 0.47! Check details and how to get it back:, f 23
height
width
The size message sets the object's size and takes width and height values (in number of pixels). The height value should be a multiple of 40 , otherwise it gets truncated to a smaller value., f 51
All the parameters from the properties window can be set via messages as well. See examples in the subpatches below:, f 39
type
size
DejaVu Sans Mono
Helvetica
Times
x
y
label offset:
The 'label' message sets the label symbol , setting it to "empty" clears it. The 'label_font' message sets font type and size and 'label_pos' sets the x/y coordinates. Note that the font type and size also affects the 'scale'., f 56
For instance , below , we have \$0 used in the label field , which gets expanded to the patch ID number. Using something like "\$1" is useful if you're using the object in an abstraction , then you can load a value passed as an argument into a parameter., f 49
Note that all the parameters that you can set by inserting a number or symbol into a field in the properties window can also load dollar sign arguments (\$0 , \$1 , \$2 , and so on). Namely , these parameters are: width , height , receive symbol , label , label offset and font size., f 49
Loading arguments in properties:
Note how you need to escape dollar signs with backslashes to set something like "\$0-x". But the backslash is not needed if you set it directly via the properties window., f 53
The 'receive' message sets a receive symbol , in which case the inlets are visually hidden (but still functional in the patch). This way , the object can communicate with a [send] object. If you set it to "empty" , the symbol is cleared., f 50
You can send values to both inlets by sending the object a list , as the values get split to separate inlets this way , as usual with other Pd objects., f 50
The 'scale' message toggles the dB-scale label on or off (on by default)., f 40
It's convenient hiding the scale of a [vu] for a stereo pair., f 32
Check the help file of env~ and slop~ for more details., f 31
convert to hz
hz
peak decay time in ms
The env~ object is dedicated to RMS analysis. Its output is in dB (0-100 range , pd style) but needs to be converted to dBFS (and we do that by simply subtracting 100)., f 31
The slop~ object is used here for peak detection. We need to convert the output to dB with rmstodb and also subtract by 100 to convert it to dBFS., f 31
Peak
RMS
peak decay time in ms, f 10
In order to use vu to display RMS and peak levels , you need to analyze a sound source and send it values. This can be done in Pd with the [env~] and [slop~] objects., f 56
VU meters usually have a decay time for the peak level. You can set this parameter in the number box below. The peak level and decay is obtained via the [slop~] object. Open the subpatch [pd vu] to see how this is done., f 56
<-- open for analysis
<--
turn on --> test sound, f 12
- [vu]: VU meter
label <symbol> - set label., f 67
receive <symbol> - set receive symbol name., f 69
label_font <f , f> -
set label type <0: DejaVu Sans Mono , 1: Helvetica , 2: Times> and font size., f 50
label_pos <f , f> - set label's x/y position., f 69
color <list> -
set colors of background , front and label. Symbols for hexadecimal values or floats for presets., f 50
- [vu]: VU meter
float - set RMS value in dbFS., f 58
float - set peak value in dbFS., f 49
size <list> - sets width and height (must be a multiple of 40)., f 64
float - RMS value in dbFS., f 32
float - RMS value in dbFS., f 32
scale <float> - nonzero shows scale (default) , zero hides it., f 66
Right click for properties (to set size , colors , labels , etc) --->, f 17
click ->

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

floatatom [-100–12]
└─▶ vu 16 120 foo7_rcv VU-Meter 60 0 0 10 #000000 #900000 1 0  (inlet 1)
    ├─▶ floatatom #5  (inlet 0: Wert)
    └─▶ floatatom #4  (inlet 0: Wert)

floatatom #3
└─▶ vu 16 120 foo7_rcv VU-Meter 60 0 0 10 #000000 #900000 1 0  (inlet 0: Pegel)
```

## Objekte

- `vu 15 160 empty empty -1 -8 0 12 #404040 #000000 1 0` ×5
- `vu 16 120 foo7_rcv VU-Meter 60 0 0 10 #000000 #900000 1 0`
- `5 -100 12 0 - - - 0` ×3
- `5 0 0 0 - - - 0` ×5
- `4 0 1000 0 - - - 0`
- `t b f` ×17
- `5 0 500 0 - - - 0`
- `pos \$1 \$2`
- `delta 1 0`
- `delta -1 0`
- `delta 0 1`
- `delta 0 -1`
- `delta 1 1`
- `delta -1 -1`
- `pack 265 350`
- `3 0 29 0 - - - 0` ×6
- `color \$1 \$2 \$3` ×4
- `9 0 0 0 - - - 0` ×2
- `t b s`
- `loadbang` ×6
- `pack symbol symbol symbol`
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #0800fc #fcfcfc #000000 0 1` ×4
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #00fc00 #000000 #000000 0 1` ×4
- `pack s s s` ×2
- `vsl 15 128 0 255 0 0 empty empty empty 0 -9 0 10 #fc0000 #000000 #000000 0 1` ×4
- `makefilename %02x` ×6
- `outlet` ×7
- `symbol #\$1\$2\$3` ×2
- `0`
- `set 64` ×2
- `route set`
- `vu 15 160 empty Label -50 20 0 12 #404040 #000000 1 0` ×3
- `expr -($f1 * 65536 + $f2 * 256 + $f3 + 1)` ×2
- `color -4.21075e+06 0 -1`
- `inlet` ×4
- `list prepend set`
- `list trim`
- `t b a`
- `pack -1 0 -1, f 14`
- `64 64 64`
- `list #404040 #000000 #000000, f 7`
- `pack 2 0 22, f 12`
- `color \$1 \$2`
- `\; pd compatibility 0.46`
- `\; pd compatibility 0.47`
- `pack 2 22, f 19`
- `pack 2 0 22, f 20`
- `4 20 100 0 - - - 0`
- `4 80 240 0 - - - 0`
- `size \$1 \$2`
- `vu 20 120 empty empty -1 -8 0 12 #404040 #000000 1 0`
- `hradio 19 1 0 4 empty empty empty 0 -8 0 10 #dfdfdf #000000 #000000 0`
- `expr ($f1+2) * 40`
- `pack 20 120`
- `label \$1`
- `4 0 3 0 - - - 0`
- `5 5 50 0 - - - 0`
- `label_font \$1 \$2`
- `vradio 19 1 0 3 empty empty empty 0 -8 0 10 #dfdfdf #000000 #000000 0`
- `symbol empty`
- `4 -200 100 0 - - - 0`
- `5 -150 150 0 - - - 0`
- `label_pos \$1 \$2`
- `symbol label`
- `symbol my\ label`
- `vu 15 120 empty label 20 10 0 20 #404040 #000000 0 0`
- `pack 20 10, f 11`
- `pack 0 20, f 11`
- `vu 15 160 empty \$0-Label -10 -18 0 12 #404040 #840000 1 0`
- `receive empty`
- `vu 15 160 \$0-vu_rcv empty -1 -8 0 12 #202020 #000000 1 0`
- `receive \\\$0-vu_rcv`
- `s \$0-vu_rcv`
- `pack -50 -20`
- `vu 15 160 empty empty -1 -8 0 12 #404040 #000000 0 0` ×2
- `scale \$1`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `env~ 1024`
- `abs~`
- `snapshot~`

_… 30 weitere Objekt-Typen (siehe .pd.txt)_

