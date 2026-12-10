# drawtext-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/drawtext-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/drawtext-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/drawtext-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 66 |
| Verbindungen | 2 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
- the field name to draw ; - an (x , y) pair giving relative coordinates ; - RGB color (0=black , 999=white , 900=red , 90=green , 9=blue , 555=grey , etc.) ; - an optional label ("cat=" for instance).
(if no -v [field name] flag was given)
In edit mode you can move , cut , copy and paste the objects., f 65
[drawnumber]/[drawsymbol]/[drawtext] take these arguments:
- Optional flags:, f 54
Arguments:
This [struct] object below defines the fields for this template. You can see them by right-clicking on the object in the "drawtext-data" window and selecting "properties."
<-- inlet sets visibility (1: visible , 0: invisible)
- "-n": make invisible initially ; - "-v [const or field name]": assign a variable to make this visible/invisible ; - "-x": disable all mouse actions ; - "-xr": disable mouse actions in run mode ; - "-xe": disable mouse actions in edit mode ; - "-e": enable single-click text selecting/editing ; - "-ne": disable all text selecting/editing., f 57
Below we use [drawsymbol] and [drawtext] to draw , respectively , a symbol whose field name is 'weasel' and a text whose field name is 'boom'. The boom example uses the -e option so that a single click enables it , whereas editing 'weasel' requires a double click., f 65
When not in "edit" mode , you can click and drag vertically on the numbers to change their values. Keyboard entry is also supported , just click and type. For numbers , symbols and text you can double click to select and change the values. These values are also readable and writeable via the [set] and [text] objects. Right click gives you properties where you can change values as well., f 65
And here we set "-ne" option to disable selecting the text:
Instead of fixed arguments to set color and position you can specify field names , for instance 'cat' to set the color here. The "-e" option allows selecting the text with a single click:, f 53
float -
NONE, f 54
sets visibility (1: visible , 0: invisible)., f 46
"-v" <symbol>: assigns a field to make it visible/invisible., f 63
"-n": makes it invisible initially., f 63
1) symbol -
field name to draw., f 46
4) symbol - optional label., f 58
2) list* - (x , y) coordinates pair (default 0 0)., f 58
3) float* - color (default 0)., f 58
* position and color can also be field names.
- draw numbers , symbols or texts fields in a scalar
"-xe": disable mouse actions in edit mode, f 63
"-x": disable both, f 63
"-e": select and edit text after a single mouse click, f 63
"-ne": disable text selection and editing, f 63
"-xr": disable mouse actions in run mode, f 63
<= click
updated for Pd version 0.57
- draw numbers , symbols or text fields in a scalar, f 52
examples:
These objects cause text representations of three types of scalar fields (float , symbo , list) to be displayed and edited. By default the text can be editing by double-clicking on the text in run mode. In addition , the "number" variant allows scrolling the value up and down., f 73
Optional creation arguments (-x , -xe , -xr , -e , -ne) control how mouse clicks are to be interpreted , allowing dragging up and down (floats only) or point-and-click text editing. Options -x , -xe , -xr disable mouse actions , either altogether or when in edit or run mode. The -e flag ("edit") allows text editing in either edit or run mode , activated by a single mouse click. The -xe flag does the opposite , forbidding editing even when the text is double-clicked in run mode., f 73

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

- `drawnumber`
- `plot`
- `drawpolygon`
- `drawsymbol`
- `drawtext` ×2
- `1`
- `0`
- `struct drawtext-template float x float y float cat float dog symbol weasel text boom, f 47`
- `drawnumber cat 0 0 0 cat=`
- `drawnumber -e dog 0 15 cat dog\ (for\ editing):\`
- `drawnumber -ne dog 0 30 900 dog\ (for\ scrolling):`
- `drawsymbol weasel 0 45 0 weasel=`
- `drawtext -e boom 0 60 0 boom=`
- `set`
- `cnv 1 570 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty args: 8 12 0 13 #9f9f9f #000000 0`
- `get`

