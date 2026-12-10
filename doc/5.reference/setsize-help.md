# setsize-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/setsize-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/setsize-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/setsize-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 63 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 6 |

## Beschreibung

see also:
struct with x/y fields and an array field named "array4" whose template is specified in "array4-template".
plot "array4"
template for the array element
draw a filled polygon for each element
arguments: template , field name
click here first
updated for Pd version 0.47
1) symbol - template name.
2) symbol - field name., f 26
set <symbol , symbol> - set template and field name., f 52
float - set the array size.
NONE
pointer - pointer to a scalar with an array field.
- change the size of a Data Structure's array.
<= click
The smallest possible size is one. If the array is resized downward the extra data are lost. If resized upward , the new elements are initialized to zeros., f 80
set size
If you don't know the template name you may specify "-" , in which case the object will figure out the template name itself , at some possible cost in efficiency and clarity., f 38
click here first:
A "set" message can set or reset a new template and array field., f 38
reload from file -->
[setsize] takes a pointer to a scalar in the right inlet. Its creation arguments specify the template and the name of an array field. Sending a number to the left inlet then sets the number of elements of the array. Note you can also use [array size] for this., f 80
- change the size of a Data Structure's array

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

msg „traverse pd-setsize-data , next“
└─▶ pointer #5  (inlet 0: Zeiger)
    ├─▶ setsize setsize-template array4  (inlet 1: Anzahl)
    └─▶ s \$0-pointer  (inlet 0: Nachricht)

floatatom [1–20] #7
└─▶ setsize setsize-template array4  (inlet 0: Zeiger)

msg „set - array4“
└─▶ setsize #26  (inlet 0: Zeiger)

msg „set setsize-template array4“
└─▶ setsize #26  (inlet 0: Zeiger)

r \$0-pointer
├─▶ setsize - array4  (inlet 1: Anzahl)
└─▶ setsize #26  (inlet 1: Anzahl)

floatatom [1–20] #31
└─▶ setsize - array4  (inlet 0: Zeiger)

floatatom [1–20] #32
└─▶ setsize #26  (inlet 0: Zeiger)

bng
└─▶ Unterpatch #33  (inlet 0: je nach Inhalt)
```

## Objekte

- `plot array4 500 1 10 15 10`
- `struct setsize-template float x float y array array4 array4-template, f 39`
- `filledpolygon 0 0 0 -5 0 0 5 5 0 0 -5`
- `struct array4-template float y`
- `pointer` ×2
- `traverse pd-setsize-data \, next`
- `5 1 20 0 - - - 0` ×3
- `setsize setsize-template array4`
- `setsize` ×3
- `element`
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 450 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 450 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 450 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 450 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `getsize`
- `array size`
- `set - array4`
- `set setsize-template array4`
- `setsize - array4`
- `s \$0-pointer`
- `r \$0-pointer`
- `inlet`
- `\; pd-setsize-data read setsize.txt`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`

