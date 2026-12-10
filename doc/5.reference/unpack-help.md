# unpack-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unpack-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unpack-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/unpack-help.pd.txt#L1>

_56 Objekte · 19 Verbindungen · Tiefe 2 · 4 Canvas-Ebene(n)_

## Beschreibung

updated for Pd version 0.33
<= creation arguments specify the types of atoms expected, f 29
unpack accepts lists or 'anythings'., f 20
By default , unpack splits two floats., f 18
The [unpack] object can also unpack pointers from a list. A pointer can be the location of a Data Structure scalar somewhere or the head of a Data Structure list. To know more about Data Structures , how to handle pointers and see examples , please refer to the 4.Data.Structure section of the Pd's tutorials., f 70
<-- open first example of the 4.data.structures section
(depends on the number of arguments)
1) list -
- split a list into atoms.
list - a list to be split into atoms.
float - unpacked float (if outlet type is float).
symbol - unpacked symbol (if outlet type is symbol).
symbols that define atoms's type: 'float' , 'symbol' , and 'pointer' , all of which can be abbreviated (default: f f).
<= click
see also:
- split a list into atoms
[unpack] takes lists of atoms and distributes them to its outlets. The creation arguments specify the number of outlets and the atom type , possible values are: float (or 'f') , symbol (or 's') and pointer (or 'p') - see [pd pointer]., f 66
abbreviated arguments -->, f 13
<-- about pointers

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „1 2“
└─▶ unpack float float symbol float float  (inlet 0: Liste)
    ├─▶ floatatom #22  (inlet 0: Wert)
    ├─▶ floatatom #21  (inlet 0: Wert)
    ├─▶ symbolatom #9  (inlet 0: Symbol)
    ├─▶ floatatom #0  (inlet 0: Wert)
    └─▶ floatatom #20  (inlet 0: Wert)

msg „3 4 shut“
└─▶ unpack float float symbol float float  (inlet 0: Liste)

msg „5 6 pick 7 8“
└─▶ unpack float float symbol float float  (inlet 0: Liste)

msg „list octave 3“
└─▶ unpack s f  (inlet 0: Liste)
    ├─▶ symbolatom #13  (inlet 0: Symbol)
    └─▶ floatatom #23  (inlet 0: Wert)

msg „pitch 69“
└─▶ unpack s f  (inlet 0: Liste)

msg „100 200“
└─▶ unpack #16  (inlet 0: Liste)
    ├─▶ floatatom #17  (inlet 0: Wert)
    └─▶ floatatom #18  (inlet 0: Wert)
```

