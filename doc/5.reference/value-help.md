# value-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/value-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/value-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/value-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 98 |
| Verbindungen | 34 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

see also:
updated for Pd version 0.51.
- nonlocal shared value (named variable)
- abbreviation
<= click
<= right click for properties, f 10
Since "\$0" only works inside objects , if you need to set a value name or a send name with it , you need to use something like a symbol or a float object. See examples below., f 67
'\$0' - the patch ID number used to force locality in Pd - is widely used in send and receive names. This is especially useful in abstractions so that each copy has local connections instead of global. Note that "\$0" is also used in send/receive names in GUIs as well as variable names in value objects., f 67
open subpatch to see how to deal with '\$0' =>
- nonlocal shared value (named variable)
float -
sets variable value., f 36
float -
(if created without argument)
symbol - sets the value name.
send <symbol> -
bang -
outputs the value., f 36
sends the value to a matching receive name.
1) symbol -
outputs variable value when receiving a bang.
send symbol (if given , 2nd inlet is suppressed , default: empty symbol)., f 36
<= click
[value] stores a numeric value which is shared between all values with the same name (which need not be in the same Pd window.), f 66
The value may also be stored or recalled in expressions via the [expr] family of objects., f 34
The [value] object can also receive float values sent via a [send] object or a message if it has a variable with the same name., f 31
You can also send the stored value to a named object such as a [receive] or another [value] , see example to the right., f 31
set the value
retrieve it
if invoked without a creation argument , [value] is assigned to an empty symbol adds a right inlet is created for setting the variable name with a "symbol" message:, f 30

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
└─▶ value help-value1 #3  (inlet 0: Wert)
    └─▶ floatatom #1  (inlet 0: Wert)

floatatom #5
└─▶ value help-value1 #7  (inlet 0: Wert)
    └─▶ floatatom #6  (inlet 0: Wert)

floatatom #8
└─▶ value help-value2  (inlet 0: Wert)
    └─▶ floatatom #9  (inlet 0: Wert)

floatatom #16
└─▶ value z  (inlet 0: Wert)

floatatom #19
└─▶ send y  (inlet 0: Nachricht)

msg „symbol help-value1“
└─▶ value #25  (inlet 1)
    └─▶ floatatom #24  (inlet 0: Wert)

msg „symbol help-value2“
└─▶ value #25  (inlet 1)

msg „send x“
└─▶ v help-value1  (inlet 0: Wert)

msg „send y“
└─▶ v help-value1  (inlet 0: Wert)

receive x
└─▶ floatatom #32  (inlet 0: Wert)

floatatom #36
└─▶ v help-value1  (inlet 0: Wert)

bng #52
└─▶ value help-value1 #7  (inlet 0: Wert)

bng #53
└─▶ value help-value2  (inlet 0: Wert)

bng #54
└─▶ value help-value1 #3  (inlet 0: Wert)

bng #55
└─▶ expr z  (inlet 0: variabler Eingang 1)
    └─▶ floatatom #15  (inlet 0: Wert)

bng #56
└─▶ value y #17  (inlet 0: Wert)
    └─▶ floatatom #20  (inlet 0: Wert)

bng #57
└─▶ value y #34  (inlet 0: Wert)
    └─▶ floatatom #35  (inlet 0: Wert)

bng #58
└─▶ value #25  (inlet 0: Wert)
```

## Objekte

- `5 0 0 0 - - - 0` ×17
- `value` ×4
- `value help-value1` ×2
- `v` ×2
- `value help-value2`
- `expr`
- `value z`
- `expr z`
- `value y` ×2
- `send y` ×2
- `\; y 5`
- `send`
- `float`
- `symbol help-value1`
- `symbol help-value2`
- `int`
- `v help-value1`
- `send x`
- `receive x`
- `receive \$0-y`
- `f \$0`
- `5 0 0 0 - \$0-y - 0`
- `symbol \$0-x`
- `value \$0-x`
- `send \$1-y`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×10
- `cnv 1 550 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`

