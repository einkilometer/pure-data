# tabwrite-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 72 |
| Verbindungen | 18 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 7 |

## Beschreibung

creation argument
is array name
set y value
change array name
updated for Pd version 0.33
- write numbers to a table
right inlet selects x value (indexed from 0). Note that input values are clipped to the range from 0 to size-1, f 37
<= array with local name, f 13
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 21
set <symbol> -
float -
set the table name., f 39
- write numbers to a table.
sets index value and write to a table., f 39
NONE
float -
sets index to write to., f 39
1) symbol - sets table name with the sample.
<= click
see also:
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
[tabwrite] writes floats into an array , input values are set in the left inlet , while the index is set on the right inlet., f 62
A list input spread values into inlets as usual in Pd, f 30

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

floatatom [0–10]
└─▶ tabwrite tabwrite-ex  (inlet 0: Index)

floatatom [0–9]
└─▶ tabwrite tabwrite-ex  (inlet 1: Wert)

msg „set tabwrite-ex“
└─▶ tabwrite tabwrite-ex  (inlet 0: Index)

msg „5 2“
└─▶ tabwrite tabwrite-ex  (inlet 0: Index)
```

## Objekte

- `tabwrite` ×3
- `4 0 10 0 - - - 0`
- `4 0 9 0 - - - 0`
- `tabread`
- `tabread4`
- `array`
- `loadbang` ×2
- `\; tabwrite-ex resize 10 \; tabwrite-ex bounds 0 10 10 0 \; tabwrite-ex xlabel -0.2 0 1 2 3 4 5 6 7 8 9 \; tabwrite-ex ylabel -0.3 0 1 2 3 4 5 6 7 8 9 10 \; tabwrite-ex 0 1 4 2 8 5 6 1 4 2 8`
- `tabwrite tabwrite-ex`
- `set tabwrite-ex`
- `set \$1`
- `symbol \$0-x`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `6 1 8 0 - - - 0`
- `array define \$0-x 10`
- `5 0 0 0 - - - 0`
- `tabwrite~`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 650 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `inlet`
- `pdcontrol`
- `dir`
- `pack s s`
- `\; pd open \$1 \$2`
- `makefilename %s/../2.control.examples`
- `15.array.pd`
- `16.more.arrays.pd`
- `cnv 19 248 198 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`
- `5 2`

