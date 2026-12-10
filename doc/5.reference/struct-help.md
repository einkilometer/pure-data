# struct-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/struct-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/struct-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/struct-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 72 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 5 |

## Beschreibung

In this example , the "struct-1" structure is defined in which "x" and "y" are "floats" , i.e. , numbers , but "z" is a text , "dog" is a symbol and "weasel" is an array of objects of structure "struct-2" , initially with 20 elements., f 56
Here is one which specifies only the floating point "y". It's used for the elements of the array shown in the other template.
see also:
anything -
- define a data structure template.
add <window> [name value]... -
add a scalar for this template to the named window (prefixed with 'pd' as in 'pd-data') , optionally initializing float or symbol fields as in 'x 10 y 50'., f 44
optional "-m" flag adds an entry to "put" menu to create a datum with this template
'new' , 'delete' , 'select' , 'deselect' , 'click' , 'displace' and 'change' notifications. Details are in "notifications" subpatch.
1) list -
template name
types and names of given fields. (Array fields also need the array's template name. They may also have a third float argument to initialize array size).
click =>
open subpatch for examples -->
- define a data structure template
A [struct] object is used to define a Data Structure template and its fields. There should be one [struct] object in each Pd window you are using as a data structure template. The arguments specify the types and names of the fields. The data types are: "float" , "symbol" , "text" and "array". Each type needs a field name. Array fields take an extra argument that specifies the template that the array elements should belong to , and an optional float arqument to initialize the number of elements., f 71
updated for Pd version 0.57
notifications -->
you can get notifications of various events affecting data belonging to a 'struct' object.
<---- an object with structure "struct-3"
Duplicating , cutting , pasting , and displacing (in edit more) or clicking on the object or dragging a corner to change the value of "z" (in run mode) are reported as messages on the outlet of the struct object.
For most messages there is only one argument , a pointer to the scalar. Exceptions: the "diaplace" message gets the change in x and y location , and the "new" message gets a flag , 1 if the object was created by Pd , 2 if it was created programmaticallt using an "append" message or object in the patch.
(x , y) displacement
1 if from editor ; 2 if from patch
new
click
change
select
deselect
delete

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

- `struct struct-1 float x float y text z symbol dog array weasel struct-2 20, f 42`
- `struct struct-2 float y`
- `struct`
- `drawpolygon`
- `drawtext`
- `plot`
- `cnv 1 590 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 600 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 600 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 600 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 600 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `struct x`
- `text`
- `get`
- `set`
- `getsize`
- `setsize`
- `element`
- `scalar`
- `pointer`
- `print struct`
- `drawpolygon 0 2 0 0 z 0 z z 0 z 0 0`
- `bng 20 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000` ×7
- `route click change displace select deselect new delete`
- `struct struct-3 float x float y float z`
- `unpack p 0 0`
- `unpack p 0`
- `5 0 0 0 - - - 0` ×3

