# setsize-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/setsize-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/setsize-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/setsize-help.pd.txt#L1>

_63 Objekte · 12 Verbindungen · Tiefe 1 · 6 Canvas-Ebene(n)_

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

