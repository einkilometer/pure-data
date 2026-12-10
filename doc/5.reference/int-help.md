# int-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/int-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/int-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/int-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 77 |
| Verbindungen | 21 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

sets the value
creation argument initializes the value
output the value
set and output the value
<= right click for properties, f 10
Since "\$0" only works inside objects , if you need to set a send name with it , you need to use something like a symbol or a float object. Note that "\$0" is also used in send/receive names in GUIs as well as variable names in value objects., f 68
'\$0' - the patch ID number used to force locality in Pd - is widely used in send and receive names , especially in abstractions so each copy has local connections instead of global., f 67
list get truncated to the first item
see also:
updated for Pd version 0.48
float -
send the stored value to a [receive] or [value] object that has the same name as the symbol (no output)., f 55
send <symbol> -
bang - output the stored value., f 62
float - the stored integer value., f 49
initially stored value (default 0)., f 38
store and output the value , non-integers are truncated.
- truncate floats and store an integer.
list -
considers the first element if it's a float , stores and outputs it.
1) float -
float - store the value , non-integers are truncated (no output)., f 65
<= click
- truncate floats and store an integer.
- abbreviation.
<-- non-integers get truncated toward zero, f 21
<-- right click for properties, f 10
open subpatch to see how to deal with '\$0' ------>, f 25
send to a named object such as a GUI , a receive or value objects -->, f 35
The [int] object stores a number initialized by its creation argument , which may be reset using its inlet and output by sending it the "bang" message. Sending a number sets a new value and outputs it. A non-integer input is truncated to an integer (a la Max) so the object can also be used to truncate values and convert from float to integers., f 72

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

floatatom #2
└─▶ int 6  (inlet 1: nur setzen (kalt))
    └─▶ floatatom #0  (inlet 0: Wert)
        └─▶ print float  (inlet 0: beliebige Nachricht)

msg „send int-help“
└─▶ int 6  (inlet 0: setzen und ausgeben (heiß))

msg „9.6“
└─▶ floatatom #1  (inlet 0: Wert)
    └─▶ int 6  (inlet 0: setzen und ausgeben (heiß))

msg „-9.6“
└─▶ floatatom #1  (inlet 0: Wert)

r int-help
└─▶ floatatom #11  (inlet 0: Wert)

msg „3 10 a“
└─▶ int 6  (inlet 0: setzen und ausgeben (heiß))

bng #34
└─▶ int 6  (inlet 0: setzen und ausgeben (heiß))

bng #39
└─▶ v int-help  (inlet 0: Wert)
    └─▶ floatatom #12  (inlet 0: Wert)
```

## Objekte

- `5 0 0 0 - - - 0` ×7
- `int 6`
- `send int-help`
- `9.6`
- `-9.6`
- `5 0 0 0 - int-help - 0`
- `r int-help`
- `v int-help`
- `send \$1-x`
- `f \$0`
- `value \$0-x`
- `5 0 0 0 - \$0-x - 0`
- `send \$1`
- `symbol \$0-y`
- `receive \$0-y`
- `int 15`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×5
- `print float`
- `3 10 a`
- `value`
- `send`
- `int` ×2
- `float`
- `i` ×2
- `cnv 1 580 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `expr int($f1)`

