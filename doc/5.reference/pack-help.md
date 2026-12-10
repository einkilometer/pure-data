# pack-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pack-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pack-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pack-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 65 |
| Verbindungen | 22 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 4 |

## Beschreibung

updated for Pd version 0.34
See also:
<= trigger
<-- open first example of the 4.Data.Structure section
The [pack] object can pack a pointer into a list. A pointer can be the location of a Data Structure scalar somewhere or the head of a Data Structure list. To know more about Data Structures , how to handle pointers and see examples , please refer to the 4.data.Structures section of the Pd tutorials., f 65
list - the packed list., f 49
bang - output the packed list., f 62
1) list -
- combine floats/symbols into a list.
(number of inlets depends on the number of arguments)
float - float input to pack into a list (if type is a float)., f 62
symbol - symbol input to pack into a list (if type is a symbol)., f 64
pointer - pointer input to pack into a list (if type is a pointer)., f 67
list of inlet types (defines the number of inlets). These can be 'float/'f' , 'symbol/'s' and 'pointer/'p'. A number sets a numeric inlet and initializes the value , 'float/f' initialized to 0 (default 0 0).
<= click
abbreviated arguments -->, f 13
<-- outputs the packed elements
<-- first inlet generates output
<- you can also send a list as Pd distributes its elements to the corresponding inlets., f 45
<-- numbers and symbols in the right inlets change the values without causing output., f 30
The [pack] object outputs a concatenated list from a series of inputs. Creation arguments set the number of inlets and their type , possible values are: float (or 'f') , symbol (or 's') and pointer (or 'p') - see [pd pointer]. A number sets a numeric inlet and initializes the value ('float'/'f' initializes to 0)., f 79
<-- about pointers
By default , [pack] takes two floats. You can use [trigger] to force an output on secondary inlets., f 36
[pack] accepts 'anythings' in the left inlet, f 26
- combine atoms into a list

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

floatatom #0
└─▶ pack 10 100 symbol float  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ listbox #20  (inlet 0: Liste)
        └─▶ print #3  (inlet 0: beliebige Nachricht)

floatatom #1
└─▶ pack 10 100 symbol float  (inlet 1: Wert 2 (kalt))

floatatom #2
└─▶ pack 10 100 symbol float  (inlet 3)

msg „symbol cat“
└─▶ pack 10 100 symbol float  (inlet 2: Wert 3 (kalt))

msg „1 2 dog“
└─▶ pack 10 100 symbol float  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))

floatatom #12
└─▶ t b f  (inlet 0: Wert)
    ├─▶ pack #10  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   └─▶ listbox #22  (inlet 0: Liste)
    │       └─▶ print #14  (inlet 0: beliebige Nachricht)
    └─▶ pack #10  (inlet 1: Wert 2 (kalt))

floatatom #13
└─▶ pack #10  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))

msg „a“
└─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ listbox #21  (inlet 0: Liste)
        └─▶ print #15  (inlet 0: beliebige Nachricht)

floatatom #18
└─▶ pack s f  (inlet 1: Wert 2 (kalt))

bng
└─▶ pack 10 100 symbol float  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
```

## Objekte

- `6 0 0 0 - - - 0` ×3
- `5 0 0 0 - - - 0` ×3
- `print` ×3
- `symbol cat`
- `pack` ×3
- `unpack`
- `1 2 dog`
- `t b f`
- `a`
- `pack s f`
- `20 0 0 0 - - - 0` ×2
- `17 0 0 0 - - - 0`
- `pack 10 100 symbol float`
- `trigger`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `inlet`
- `pdcontrol`
- `dir`
- `\; pd open 01.introduction.pd \$1/../4.data.structures`
- `cnv 1 575 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty n: 8 12 0 13 #7c7c7c #000000 0`

