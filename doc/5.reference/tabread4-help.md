# tabread4-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 76 |
| Verbindungen | 20 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 7 |

## Beschreibung

index
creation argument
gives array name
change array name
updated for Pd version 0.43
output = tabread4-ex[index]
You can also load '\$0' in a float object and send it to a message that works like a send to send messages to an array., f 40
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
<- array with local name, f 13
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 21
- 4-point-interpolating table lookup
set <symbol> -
float -
set the table name., f 42
float -
value of index input.
- 4-point-interpolating table lookup.
sets table index and output its value with interpoation., f 42
1) symbol - sets table name with the sample.
<= click
See also:
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
The [tabread4] object reads values from an array ("table") according to an index , applying four-point polynomial interpolation. Indices should range from 1 to (size-2) so that the 4-point interpolation is meaningful. You can shift-drag the number box to see the effect of interpolation. Indices outside of the range are replaced by the nearest index in range (from 1 to 8 in this example)., f 90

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

msg „set tabread4-ex“
└─▶ tabread4 tabread4-ex  (inlet 0: Index)
    └─▶ floatatom  (inlet 0: Wert)

hsl
└─▶ floatatom [1–8]  (inlet 0: Wert)
    └─▶ tabread4 tabread4-ex  (inlet 0: Index)
```

## Objekte

- `6 1 8 0 - - - 0` ×2
- `6 0 0 0 - - - 0` ×2
- `tabwrite~`
- `tabwrite`
- `tabsend~`
- `tabreceive~`
- `tabplay~`
- `tabread`
- `set tabread4-ex`
- `tabread4 tabread4-ex`
- `loadbang` ×3
- `\; tabread4-ex resize 10 \; tabread4-ex bounds 0 10 10 0 \; tabread4-ex xlabel -0.2 0 1 2 3 4 5 6 7 8 9 \; tabread4-ex ylabel -0.3 0 1 2 3 4 5 6 7 8 9 10 \; tabread4-ex 0 8 4 2 8 5 6 1 8 4 2`
- `hsl 162 19 1 8 0 0 empty empty empty -2 -8 0 10 #dfdfdf #000000 #000000 0 1`
- `f \$0`
- `set \$1`
- `symbol \$0-x`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `array define \$0-x 10`
- `tabread4` ×3
- `\; \$1-x 0 1 0 -1 0 1 0 -1 1 0 -1`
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
- `tabread4~`
- `array`
- `cnv 19 248 198 empty empty empty 20 12 0 12 #e0e0e0 #404040 0`

