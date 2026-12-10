# tabread-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread-help.pd.txt#L1>

_71 Objekte · 19 Verbindungen · Tiefe 2 · 7 Canvas-Ebene(n)_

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

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom [0–9]
└─▶ tabread table-ex  (inlet 0: Index)
    └─▶ floatatom  (inlet 0: Wert)

msg „set table-ex“
└─▶ tabread table-ex  (inlet 0: Index)
```

