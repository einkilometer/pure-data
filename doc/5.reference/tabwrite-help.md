# tabwrite-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabwrite-help.pd.txt#L1>

_72 Objekte · 18 Verbindungen · Tiefe 2 · 7 Canvas-Ebene(n)_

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

