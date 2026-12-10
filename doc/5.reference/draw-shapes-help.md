# draw-shapes-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/draw-shapes-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/draw-shapes-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/draw-shapes-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 72 |
| Verbindungen | 5 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
[filledpolygon] and [filledcurve] take the same inlet input. As for the arguments , they take an extra first argument to specify interior color. Here we have ; - an interior color of red (900) ; - the outline color controlled by the "dog" field ; - an outline width of 3 ; - the three pair of coordinates that now describe a closed and filled triangle of altitude "cat".
(if no "-v <field-name>" flag was given)
<-- inlet sets visibility (1: visible , 0: invisible)
Flags:, f 65
Arguments (numbers or field names like "weasel" below):, f 67
- color (0=black , 999=white , 900=red , 90=green , 9=blue , 555=grey , etc.) ; - line width ; - (x , y) pairs giving coordinates of each vertice in the shape (at least two pairs are needed to draw a line)., f 65
The example above has the line color 0 (black) that is 5 pixels thick and 3 pairs of coordinates to draw an opened triangle with the height set by "weasel" (this also makes the height settable via click and dragging , unless flags disable this). the [drawcurve] object below draws a red line over the 3 points using a bezier curve., f 63
The [struct] object below defines the fields for this template. We have 2 of them in the "data" window and you can see their fields' values by right-clicking on the object and selecting "properties". The fields x and y automatically govern the placement of the object as a whole., f 57
<-- visibility
The [filledcurve] below is invisible by default via the '-n' flag. Click on the toggle to draw a closed shape over the given points using a bezier curve , interior color is green (90) and line color is given by the 'cat' field. It
<-- visibility
Creation arguments for [drawpolygon] and [drawcurve]:
- "-n": make invisible initially ; - "-v [const or name]": assign a field to set visibility ; - "-xv": disable dragging vertices when in "run" mode (but keep reporting mouse clicks) ; - "-xr": disable all mouse actions when in "run" mode ; - "-xe": disable all mouse actions when in "edit" mode (all drawing instructions in the scalar need this flag) ; - "-x": set both "-xr" and "-xe" , disabling all mouse actions (all drawing instructions in the scalar need this flag) ;, f 63
- draw shapes for data structures, f 17
float -
NONE, f 51
sets visibility (1: visible , 0: invisible)., f 46
"-xr": disable mouse actions when in "run" mode., f 63
"-n": makes it invisible initially., f 63
"-xe": disable mouse actions when in "edit" mode., f 63
"-x": set both "-xr" and "-xe" , disabling all mouse actions., f 63
1) float* -
2) float* - line width (default 1)., f 60
* all of the above can also be field names.
3 list* - (x , y) pairs giving coordinates of each vertice.
"-xv":
disable dragging vertices when in "run" mode (keeps reporting mouse clicks)., f 56
line color , filled shapes have an extra first interior color (default 0 , 0)., f 48
"-v": <symbol>: assigns a field to make it visible/invisible., f 63
- draw polygon shapes in a scalar.
- draw shapes with bezier curve in a scalar.
"-d": dragging in interior displaces the entire scalar., f 63
<= click
explanation is here -->
Use these objects to draw straight and curved shapes according in a scalar., f 62
updated for Pd version 0.56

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

- `plot`
- `drawpolygon` ×2
- `drawcurve` ×2
- `filledpolygon` ×2
- `filledcurve` ×2
- `1` ×2
- `0` ×2
- `struct drawshapes-template float x float y float weasel float dog float cat, f 42`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `filledpolygon 900 dog 3 15 0 25 cat 35 0`
- `filledcurve -n 90 cat 8 -50 125 50 250 150 125`
- `drawcurve 900 3 -10 0 25 dog 60 0`
- `drawpolygon 0 5 0 0 25 weasel 50 0`
- `set`
- `drawtext`
- `cnv 1 570 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty args: 8 12 0 13 #9f9f9f #000000 0`
- `get`

