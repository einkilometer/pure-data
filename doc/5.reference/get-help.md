# get-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/get-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/get-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/get-help.pd.txt#L1>

_75 Objekte · 16 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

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

