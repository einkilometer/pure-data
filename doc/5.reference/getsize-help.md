# getsize-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/getsize-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/getsize-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/getsize-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 53 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 5 |

## Beschreibung

see also:
plot array5
struct with x/y fields and an array field named "array5" whose template is specified in "array5-template".
arguments: template , field name, f 32
updated for Pd version 0.47
If you don't know the template name you may specify "-" , in which case the object will figure out the template name itself , at some possible cost in efficiency and clarity., f 41
2) symbol - field name., f 26
set <symbol , symbol> - set template and field name., f 63
pointer - pointer to a scalar with an array field.
1) symbol - template name.
float - array's size when receiving a pointer.
- get the size of a Data Structure's array.
<= click
click here first:
A "set" message can set or reset a new template and array field., f 41
template for the array element
draw a filled polygon for each element
the size of field "array5".
When sent a pointer to a scalar , [getsize] looks up a given array field and outputs its number of elements. The template and field name are specified as creation arguments. The smallest possible size is one. Note you can also use [array size] for this., f 77
- get the size of a Data Structure's array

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

msg „traverse pd-getsize-data , next“ #6
└─▶ pointer #5  (inlet 0: Zeiger)
    └─▶ getsize getsize-template array5  (inlet 0: Zeiger)
        └─▶ floatatom #7  (inlet 0: Wert)

msg „traverse pd-getsize-data , next“ #19
└─▶ pointer #17  (inlet 0: Zeiger)
    ├─▶ getsize #20  (inlet 0: Zeiger)
    │   └─▶ floatatom #21  (inlet 0: Wert)
    └─▶ getsize - array5  (inlet 0: Zeiger)
        └─▶ floatatom #18  (inlet 0: Wert)

msg „set - array5“
└─▶ getsize #20  (inlet 0: Zeiger)

msg „set getsize-template array5“
└─▶ getsize #20  (inlet 0: Zeiger)
```

## Objekte

- `struct getsize-template float x float y array array5 array5-template, f 39`
- `plot array5 500 1 10 15 20`
- `pointer` ×3
- `setsize`
- `traverse pd-getsize-data \, next` ×2
- `5 0 0 0 - - - 0` ×3
- `getsize` ×3
- `element`
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 500 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 500 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 500 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 500 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `array size`
- `getsize - array5`
- `set - array5`
- `set getsize-template array5`
- `getsize getsize-template array5`
- `filledpolygon 0 0 0 -5 0 0 5 5 0 0 -5`
- `struct array5-template float y`

