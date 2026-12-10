# set-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-help.pd.txt#L1>

_79 Objekte · 20 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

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
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

