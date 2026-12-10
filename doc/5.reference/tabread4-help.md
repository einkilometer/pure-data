# tabread4-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread4-help.pd.txt#L1>

_76 Objekte · 20 Verbindungen · Tiefe 2 · 7 Canvas-Ebene(n)_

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

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „set tabread4-ex“
└─▶ tabread4 tabread4-ex  (inlet 0: Index)
    └─▶ floatatom  (inlet 0: Wert)

hsl
└─▶ floatatom [1–8]  (inlet 0: Wert)
    └─▶ tabread4 tabread4-ex  (inlet 0: Index)
```

