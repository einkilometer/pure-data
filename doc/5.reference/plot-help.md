# plot-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/plot-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/plot-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/plot-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 78 |
| Verbindungen | 3 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 7 |

## Beschreibung

Optional flags:
Arguments:
Creation arguments:
(if no -v [field name] flag was given)
- optional word "curve" to specify Bezier curve ; - array field name to plot ; - color (0=black , 999=white , 900=red , 90=green , 9=blue , 555=grey , etc.) ; - line width ; - relative x and y location ; - x spacing, f 49
here's the [struct] for all this:, f 19
This plots a red trace (500) of width 1 starting at point (10 , 15). Horizontal spacing is 20 and the black diamonds come from the template of the array1 element itself - check [pd array1-template]., f 54
This draws the blue curved array. If a "w" variable is present in the template as for array3 (see [pd array3-template]) , the line width argument is ignored and the "w" variable sets the width value for each element. The value of 'w' is drawn in [pd array3-template]., f 46
- "-c": sets to Bezier curve plot ; - "-n": make invisible initially ; - "-v [const or name]": set visibility of array ; - "-vs [const or name]": to set visibility of element scalars ; - "-e [const or name]": enable/disable editing ; - "-x [name]": use different field name for x ; - "-y [name]": use different field name for y ; - "-w [name]": use different field name for w, f 52
<-- visibility
<-- inlet sets visibility (1: visible , 0: invisible)
The [plot] above plots a curved green spiral with: color 90 , line width 4 , location (150 , -30). Open the [pd array2-template] subpatch to check the template for "array2". Since the template contains an "x" variable , [plot] ignores the 'x spacing' argument and takes x from the data itself., f 50
template for array1 , contains only a "y' field for the value of "y" in the array., f 51
This adds a diamond shape to each element in the array, f 28
template for array2. This also contains a "x' field for the 'x' spacing of elements , so you can drag/set them anywhere and the 'x' spacing argument is ignored in [plot]., f 53
no drawing instructions for the elements
see also:
template for array3. This contains a "w' field for line width , so you can drag/set it for each element in the array , so the line width argument is ignored in [plot]., f 62
draw values for 'w' field
updated for Pd version 0.52
float -
NONE, f 54
1) symbol -
3) float* - color (default 0)., f 70
"-n": makes it invisible initially., f 61
(optional) 'curve' sets to Bezier curve (default polygon).
2) symbol -
4) float* - line width (default 1)., f 70
5) list* - relative x and y location (default 0 0)., f 69
6) float* - x spacing., f 70
* can also be field names.
"-c": sets to Bezier curve plot., f 61
"-x <symbol>": sets a different field name for x., f 70
"-y <symbol>": sets a different field name for y., f 70
"-w <symbol>": sets a different field name for w., f 70
"-e <float/symbol": constant of field name to enable/disable mouse actions., f 75
"-v <float/symbol>": constant of field name to make it visible/invisible., f 76
"-vs <float/symbol>": constant of field name to set scalars visible/invisible., f 78
array field name to plot., f 58
sets visibility (1: visible , 0: invisible) if no "-v" flag is given., f 48
- draw array in a scalar.
<= click
explanation is in here -->
- draw array in a scalar
Use [plot] to draw array fields in scalars. Arrays have a separate template for its elements , whose drawing instructions are also drawn by [plot]., f 50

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

- `struct plot-template float x float y array array1 array1-template array array2 array2-template array array3 array3-template, f 20`
- `1`
- `0`
- `plot -c array3 9 1 100 50 35`
- `plot array1 500 1 10 15 20`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `plot -n curve array2 90 4 150 -30`
- `filledpolygon 0 0 0 -5 0 0 5 5 0 0 -5`
- `struct array1-template float y`
- `struct array2-template float x float y`
- `plot` ×2
- `drawpolygon`
- `struct array3-template float y float w`
- `drawnumber w -5 -15`
- `array`
- `element`
- `cnv 1 500 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 575 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 575 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 575 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 575 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 575 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 575 1 empty empty args: 8 12 0 13 #9f9f9f #000000 0`
- `drawtext`

