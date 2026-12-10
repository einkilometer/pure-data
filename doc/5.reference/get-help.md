# get-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/get-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/get-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/get-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 75 |
| Verbindungen | 16 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

see also:
a struct with x/y coordinate fields and a 's' symbol field.
draw a filled polygon
drawing instruction for the 's' field
output next item
First argument selects template.
x output
y output
s output
updated for Pd version 0.47
If there are zero or one data fields specified , you can use the "set" message to change the template and/or field name on the fly:, f 47
wild card template, f 9
If you have data whose template is variable (from a heterogeneous list , for example) you can use the template "-" as a wild card. In Pd 0.47 and earlier , there is no penalty for this , but future versions may run faster with pre-specified templates than with "-" (by looking up the variable names in advance)., f 47
- get values from a scalar
1) symbol -
pointer -
pointer to a Data Structure scalar., f 46
set <symbol , symbol> -
set template and field name (if none or just one argument is given)., f 47
template name., f 28
2) list -
one or more field names (defines number of outlets).
('n' outlets depends on number of arguments)
- get field values (floats/symbols) from a scalar.
float - float field value (if type is a float)., f 49
symbol - symbol field value (if type is a symbol).
<= click
Remaining args are field names.
end of list
When receiving a pointer to a scalar , [get] retrieves fields from it by name. The fields can be floats or symbols , not texts (in which case you should use [text get]). Fields from arrays can be accessed with pointers from [element] or you can use [array get]., f 65
output first scalar in list
click --> first, f 10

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

msg „next“
└─▶ pointer #13  (inlet 0: Zeiger)
    ├─▶ get get-template x y s  (inlet 0: Zeiger)
    │   ├─▶ floatatom #11  (inlet 0: Wert)
    │   ├─▶ floatatom #12  (inlet 0: Wert)
    │   └─▶ symbolatom  (inlet 0: Symbol)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        └─▶ msg „traverse pd-get-data , next“ #10  (inlet 0: Bang löst Ausgabe aus)
            └─▶ pointer #13  (inlet 0: Zeiger)

msg „traverse pd-get-data , next, f 17“
└─▶ pointer #24  (inlet 0: Zeiger)
    └─▶ get - x  (inlet 0: Zeiger)
        └─▶ floatatom #31  (inlet 0: Wert)

msg „traverse pd-get-data , next“ #25
└─▶ pointer #26  (inlet 0: Zeiger)
    └─▶ get #27  (inlet 0: Zeiger)
        └─▶ floatatom #44  (inlet 0: Wert)

msg „set get-template x“
└─▶ get #27  (inlet 0: Zeiger)

msg „set - y“
└─▶ get #27  (inlet 0: Zeiger)
```

## Objekte

- `set`
- `append`
- `getsize`
- `setsize`
- `element`
- `next`
- `filledpolygon 9 0 1 0 0 20 0 20 30 0 30`
- `struct get-template float x float y symbol s`
- `drawsymbol s 0 -5`
- `get` ×3
- `traverse pd-get-data \, next` ×2
- `5 0 0 0 - - - 0` ×4
- `pointer` ×4
- `get get-template x y s`
- `6 0 0 0 - - - 0`
- `bng 19 250 50 0 empty empty empty 0 -6 0 8 #dfdfdf #000000 #000000`
- `traverse pd-get-data \, next, f 17`
- `set get-template x`
- `set - y`
- `get - x`
- `cnv 1 530 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 'n': 8 12 0 13 #9f9f9f #000000 0`
- `text get`
- `array get`

