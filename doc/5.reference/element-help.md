# element-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/element-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/element-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/element-help.pd.txt#L1>

_63 Objekte · 13 Verbindungen · Tiefe 1 · 5 Canvas-Ebene(n)_

## Beschreibung

see also:
plot array6
struct with x/y fields and an array field named "array6" whose template is specified in "array6-template".
This adds a diamond shape to each element in the array, f 28
template for the array element
index
click here first
updated for Pd version 0.47
If you don't know the template name you may specify "-" , in which case the object will figure out the template name itself , at some possible cost in efficiency and clarity., f 85
float -
1) symbol - template name.
set element's index and output its pointer., f 46
pointer - pointer to a template containing an array field.
pointer - pointer to an element in an array.
2) symbol - field name (should be an array field).
set <symbol , symbol> - set template and array field name., f 69
- get pointer to a Data Structure's array element.
<= click
Indices range from 0 to the number of elements minus one (indices out of range are quietly replaced by the nearest endpoint.), f 85
set template and field name
value of y
template name , field name
arguments:
<- pointer to a single element
[element] takes a pointer at right and an index number at left. It looks up a field from the pointer , which should be an array , and outputs the pointer to an element of the array specified by the index number. (There are no pointers to arrays themselves , just to individual elements.) The template and field name are specified as creation arguments. Note that [array] can also access Data Structure's arrays and perform operations on its elements as well., f 85
- get pointer to a Data Structure's array element

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „traverse pd-element-data , next“
└─▶ pointer #8  (inlet 0: Zeiger)
    ├─▶ element element-template array6  (inlet 1: Index)
    │   └─▶ get array6-template y  (inlet 0: Zeiger)
    │       └─▶ floatatom  (inlet 0: Wert)
    ├─▶ element #30  (inlet 1: Index)
    │   └─▶ get array6-template y  (inlet 0: Zeiger)
    └─▶ element - array6  (inlet 1: Index)
        └─▶ get array6-template y  (inlet 0: Zeiger)

floatatom [-5–15] #10
└─▶ element element-template array6  (inlet 0: Zeiger)

msg „set element-template array6“
└─▶ element #30  (inlet 0: Zeiger)

msg „set - array6“
└─▶ element #30  (inlet 0: Zeiger)

floatatom [-5–15] #35
└─▶ element - array6  (inlet 0: Zeiger)

floatatom [-5–15] #36
└─▶ element #30  (inlet 0: Zeiger)
```

