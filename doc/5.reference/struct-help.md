# struct-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/struct-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/struct-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/struct-help.pd.txt#L1>

_72 Objekte · 14 Verbindungen · Tiefe 1 · 5 Canvas-Ebene(n)_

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

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text
(keine Quellen mit ausgehenden Kanten gefunden)
```

