# set-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 79 |
| Verbindungen | 20 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
output next item
Remaining args are names of fields.
a struct with x/y coordinate fields and a 's' symbol field.
draw a filled polygon
drawing instruction for the 's' field
x value
y value
updated for Pd version 0.47
You can use the template "-" as a wild card (this may be slower than if you use a specific template name). Also , if there are zero or one fields specified , you can send a "set" message to set a new template name and field name:, f 73
First argument sets template.
output first scalar in list =>
- set values in a scalar
<= click
number of arguments set 'n' fields and we create 'n' inlets for them., f 70
symbol - structure name., f 49
list - symbols for field names (each creates an inlet).
pointer - a pointer to the scalar.
none
set <symbol , symbol> -
if none or just one field is given , you can use 'set' to set struct name and field., f 47
"-symbol" - so you can set symbol values.
bang - set values with previously given data., f 54
float - set float value in field (if type is a float).
symbol - set symbol value in field (if type is a symbol).
- set field values (floats or symbols) of a scalar.
[set] takes a pointer to a scalar in its rightmost inlet. The remaining inlets set fields values for floats and symbols (no text , in which case you should use [text set]). Arrays are accessed using the [element] object , but you can also use [array set] instead. Only the leftmost inlet is "hot" and it also takes "bang" messages., f 73
To set fields whose values are symbols , give the set object the "-symbol" argument. (Unfortunately , you can't mix symbols and numbers in the same [set] object.), f 73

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

msg „next“ #5
└─▶ pointer #8  (inlet 0: Zeiger)
    └─▶ set set-template x y, f 23  (inlet 2: Wert)

floatatom [0–200] #6
└─▶ set set-template x y, f 23  (inlet 0: Zeiger)

floatatom [0–200] #7
└─▶ t b f  (inlet 0: Wert)
    ├─▶ set set-template x y, f 23  (inlet 0: Zeiger)
    └─▶ set set-template x y, f 23  (inlet 1: Feldname)

msg „traverse pd-set-data , next“ #12
└─▶ pointer #8  (inlet 0: Zeiger)

msg „next“ #20
└─▶ pointer #21  (inlet 0: Zeiger)
    └─▶ set -symbol set-template s  (inlet 1: Feldname)

msg „traverse pd-set-data , next“ #22
└─▶ pointer #21  (inlet 0: Zeiger)

msg „symbol monkey“
└─▶ symbolatom  (inlet 0: Symbol)
    └─▶ set -symbol set-template s  (inlet 0: Zeiger)

msg „symbol fish“
└─▶ symbolatom  (inlet 0: Symbol)

floatatom #31
└─▶ set - x  (inlet 0: Zeiger)

msg „traverse pd-set-data , next“ #32
└─▶ pointer #33  (inlet 0: Zeiger)
    ├─▶ set #30  (inlet 1: Feldname)
    └─▶ set - x  (inlet 1: Feldname)

floatatom #34
└─▶ set #30  (inlet 0: Zeiger)

msg „set set-template x“
└─▶ set #30  (inlet 0: Zeiger)

msg „set - x“
└─▶ set #30  (inlet 0: Zeiger)
```

## Objekte

- `append`
- `getsize`
- `setsize`
- `element`
- `next` ×2
- `5 0 200 0 - - - 0` ×2
- `pointer` ×4
- `traverse pd-set-data \, next` ×3
- `struct set-template float x float y symbol s`
- `filledpolygon 9 0 1 0 30 20 30 20 60 0 60`
- `drawsymbol s 25 50 0 s\ =\`
- `set set-template x y, f 23`
- `get`
- `set` ×3
- `set -symbol set-template s`
- `10 0 0 0 - - - 0`
- `symbol monkey`
- `symbol fish`
- `set - x` ×2
- `5 0 0 0 - - - 0` ×2
- `set set-template x`
- `t b f`
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 'n': 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty rightmost: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `text set`
- `array set`

