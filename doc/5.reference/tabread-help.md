# tabread-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 71 |
| Verbindungen | 19 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 7 |

## Beschreibung

index
creation argument
gives array name
change array name
updated for Pd version 0.43
output = table-ex[index]
<= array with local name, f 13
You can also load '\$0' in a float object and send it to a message that works like a send to send messages to an array., f 40
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 21
- non-interpolating table lookup
set <symbol> -
float -
- non-interpolating table lookup.
sets table index and output its value.
set the table name., f 38
float -
value of index input.
1) symbol - sets table name with the sample.
<= click
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
see also:
The [tabread] object reads values from an array ("table") according to an index. The index is rounded down to the next lower integer. Values in the table correspond to indices (starting at 0). Indices outside of the range are replaced by the nearest index in range (from 0 to 9 in this example)., f 84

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

floatatom [0–9]
└─▶ tabread table-ex  (inlet 0: Index)
    └─▶ floatatom  (inlet 0: Wert)

msg „set table-ex“
└─▶ tabread table-ex  (inlet 0: Index)
```

## Objekte

- `tabread` ×3
- `4 0 9 0 - - - 0` ×2
- `5 0 0 0 - - - 0` ×2
- `tabwrite`
- `tabread4`
- `tabread table-ex`
- `set table-ex`
- `loadbang` ×3
- `\; table-ex resize 10 \; table-ex bounds 0 10 10 0 \; table-ex xlabel -0.2 0 1 2 3 4 5 6 7 8 9 \; table-ex ylabel -0.3 0 1 2 3 4 5 6 7 8 9 10 \; table-ex 0 1 4 2 8 5 6 1 4 2 8`
- `f \$0`
- `set \$1`
- `symbol \$0-x`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `array define \$0-x 10`
- `\; \$1-x 0 1 0 -1 0 1 0 -1 0 1 0`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 700 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `inlet`
- `pdcontrol`
- `dir`
- `pack s s`
- `\; pd open \$1 \$2`
- `makefilename %s/../2.control.examples`
- `15.array.pd`
- `16.more.arrays.pd`
- `tabread~`
- `array`
- `cnv 19 248 198 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`

