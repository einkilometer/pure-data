# int-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/int-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/int-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/int-help.pd.txt#L1>

_77 Objekte · 21 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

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

