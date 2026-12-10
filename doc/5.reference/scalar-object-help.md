# scalar-object-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/scalar-object-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/scalar-object-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/scalar-object-help.pd.txt#L1>

_72 Objekte · 14 Verbindungen · Tiefe 2 · 4 Canvas-Ebene(n)_

## Beschreibung

see also:
(click for details:), f 11
creation arguments:
send a pointer to a named receive object
draw a black square
here's the template:
bang to output a pointer to the scalar
- defines and maintains a scalar.
<= click
send <symbol> - send pointer to a named receive object, f 61
- defines and maintains a scalar.
bang - output a pointer to the scalar., f 52
-k: saves/keeps the contents with the patch.
pointer - a pointer to the scalar.
1) symbol - template name.
- optional -k flag to keep contents
- template name, f 35
- optional name (TBW), f 35
click to open or edit scalar:
read/write a file (not yet)
- create , store , and/or edit one
(later)
- more stuff
The first argument sets the function:
updated for Pd version 0.49
- create a scalar datum (default [scalar define]).
experimental - doesn't do much yet. This has been included in 0.45 to check that its design will work coherently with the array and text objects., f 67

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text
(keine Quellen mit ausgehenden Kanten gefunden)
```

