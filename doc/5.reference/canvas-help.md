# canvas-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/canvas-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/canvas-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/canvas-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 117 |
| Verbindungen | 11 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 15 |

## Beschreibung

This is the subpatch window. Use "inlet" and "outlet" objects to create inlets/outlets on the parent window. Note that the given subwindow name appears at the top bar., f 44
(newer and better replacement for "table")., f 26
The put menu allows you to create an array , which needs a graph to be displayed. At creation , you can specify if you want the array to be included in a new graph or in a graph previously created., f 67
- graphical array of numbers (a graph with an array), f 28
updated for Pd version 0.52
For details on how to work with arrays , click and open the files below from the '2.control' examples., f 39
see also:
1) symbol -
- define a subpatch.
depends on [inlet(~)]/[outlet(~)] objects
sets the subpatch name that you can use to send messages to (see 'dynamic patching' in 'pd-messages' file)., f 56
- "graph": subpatch "with graph on parent".
<= click
list - sets values into array , first element is starting index (from 0)., f 74
const <float> - optional float sets a constant value to all indexes (default 0)., f 83
resize <float> - resizes the array., f 84
sinesum <list> -
first element sets array size , remaining elements set amplitude of sine components., f 67
cosinesum <list> -
first element sets array size , remaining elements set amplitude of cosine components., f 67
print - prints array information (name , type , size) on the terminal window., f 75
read <symbol> - load contents from a text file with the symbol name., f 83
write <symbol> - save contents to a text file with the symbol name., f 84
rename <symbol> - renames the array to a new name defined by the given symbol., f 85
bounds <list> - sets rectangle bounds (xmin , ymax , xmax , ymin)., f 83
vis <float> - zero hides array , non zero shows it., f 81
width <float> - sets array's width (default 1)., f 83
color <float> - sets array color in the same format as Data Structures., f 83
edit <float> - non zero allows editing with the mouse , zero prevents it., f 82
style <float> - sets display style (0-point , 1-polygon , 2-bezier)., f 83
normalize <float> -
normalizes to maximum absolute amplitude set by optional float (default 1)., f 67
xticks <list> -
sets a point to put a tick , the interval between ticks , and the number of ticks overall per large tick., f 67
yticks <list> - same as above for the 'y' axis., f 83
NONE (input is via messages sent to the array name).
- "array": graphical array
xlabel <list> - first element is a label offset , remaining are the values to label., f 83
ylabel <list> - first element is a label offset , remaining are the values to label., f 83
<= click
1) symbol -
NONE
NONE
2) float -
sets array name (default internal).
sets array size (default 100).
- create a subpatch with an array.
<-- optional creation args: name , size
<= click
<-- click to open
right click to open -->
<-- click to open examples.
A 'canvas' is a patch window. By typing "pd" into an object box , you create a 'subwindow' (or a 'subpatch'). An optional argument sets its name. Click to open and right click on it to access its canvas properties., f 55
You can send messages to the canvas of a subpatch by sending them to the subpatch's name , which is useful for Dynamic Patching (see [pd-messages] below). Alternatively , you can also use the [namecanvas] object., f 66
- create a subpatch
- graph (subpatch with graph on parent), f 21
With the put menu , you can create a 'graph' , which is a subpatch with the canvas properties set to "graph on parent". This creates a rectangular subregion of the canvas' window in which you can display GUIs , comments , arrays and data structures scalars. Below we have a graph displaying a couple of GUI objects., f 55
- create subpatch with an array
(using canvas [cnv] for background color), f 23
(deprecated alias)
or
[table] builds a subpatch with an array inside , but the array contents (and other properties) aren't saved with the patch (you can use the newer [array] object instead)., f 62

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

msg „15.array.pd“
└─▶ Unterpatch #23  (inlet 0: je nach Inhalt)

msg „16.more.arrays.pd“
└─▶ Unterpatch #23  (inlet 0: je nach Inhalt)
```

## Objekte

- `table` ×2
- `table help-tab1 25`
- `array`
- `inlet` ×4
- `outlet` ×2
- `inlet~`
- `outlet~`
- `bng 30 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `5 0 0 0 - - - 16`
- `namecanvas`
- `pd-messages`
- `cnv 1 990 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 2 590 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 590 5 empty empty INLETS/OUTLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 5 590 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 700 2 empty empty METHODS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 700 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 5 700 5 empty empty INLETS/OUTLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 460 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 460 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 5 460 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 460 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `pdcontrol`
- `dir`
- `pack s s`
- `loadbang`
- `\; pd open \$1 \$2`
- `makefilename %s/../2.control.examples`
- `15.array.pd`
- `16.more.arrays.pd`
- `all_guis`
- `cnv 19 198 138 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`

