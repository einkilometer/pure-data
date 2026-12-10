# append-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/append-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/append-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/append-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 65 |
| Verbindungen | 11 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

click on these messages first:
see also:
updated for Pd version 0.47
<= click
set <symbol , symbol> -
2) list -
(arguments set 'n' fields and creates an inlet for each)
1) symbol - set template name., f 58
set field names and create an inlet for each (one inlet is created by default)., f 45
float - set field value and append a new item.
float - set field value.
pointer - a pointer to a scalar or head of list to append to., f 61
pointer - a pointer to added item in the Data Structure list., f 61
if none or just one field is given , you can use 'set' to set a template name and field., f 43
- add a scalar to a Data Structure list.
click this first --->, f 10
x
y
z
If there are no field arguments or just one specified field , you can use a "set" message to set both the template and field., f 59
A filled polygon whose border and interior color is specified by the numeric 'z' field., f 48
A scalar with this template is added with the [append] object in the parent patch., f 42
A template with 3 fields: x/y coordinates and a z field used to set the border and fill color of a filled polygon., f 45
The creation arguments specify the template of a new scalar to append and its field name(s) you wish to initialize. There should be at least one field name and each field name creates a corresponding inlet. The inlets can only take floats , so you have to specify field variables that can only take numeric values. If you need to set other values (such as symbols) you need other objects to set these fields., f 82
To append objects , send numbers to set the field values. The leftmost inlet is the "hot" that adds the item. The [append]'s pointer is updated to point to the newly added scalar and the new pointer is output via the outlet. To insert to the beginning of a list , you can point to the "head" of the list with [pointer] as below., f 82
<-- add
go to (and output) "head" of empty list
click to clear list ->, f 13
- add a scalar to a Data Structure list
The [append] object adds a scalar to a Data Structure list. It needs a pointer in its the rightmost inlet to a scalar so it can append an item next to it. The pointer can also be to the "head" (beginning) of a list (which can be an empty list)., f 82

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

floatatom [0–150]
└─▶ t f f  (inlet 0: Wert)
    ├─▶ append append-template x y z  (inlet 0: Wert)
    ├─▶ append append-template x y z  (inlet 1: Liste)
    └─▶ append append-template x y z  (inlet 2)

floatatom [0–250]
└─▶ append #4  (inlet 0: Wert)

loadbang
└─▶ msg „; pd-append-data clear“  (inlet 0: Bang löst Ausgabe aus)

msg „traverse pd-append-data , bang“ #20
└─▶ pointer #2  (inlet 0: Zeiger)
    └─▶ append #4  (inlet 1: Liste)

msg „traverse pd-append-data , bang“ #22
└─▶ pointer #0  (inlet 0: Zeiger)
    └─▶ append append-template x y z  (inlet 3)

msg „set append-template x“
└─▶ append #4  (inlet 0: Wert)
```

## Objekte

- `pointer` ×3
- `5 0 150 0 - - - 0`
- `5 0 250 0 - - - 0`
- `append` ×3
- `loadbang`
- `get`
- `set`
- `getsize`
- `setsize`
- `element`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 'n': 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty rightmost: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `\; pd-append-data clear`
- `traverse pd-append-data \, bang` ×2
- `append append-template x y z`
- `t f f`
- `set append-template x`
- `filledpolygon z z 0 0 0 20 0 20 30 0 30`
- `struct append-template float x float y float z`
- `struct`

