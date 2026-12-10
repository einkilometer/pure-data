# tabread~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/tabread~-help.pd.txt#L1>

_109 Objekte · 39 Verbindungen · Tiefe 2 · 10 Canvas-Ebene(n)_

## Beschreibung

"set" message permits you to switch between arrays, f 25
creation argument initializes array name, f 24
incoming signal is index. Indices should range from 0 to (size-1)., f 34
see also:
- non-interpolating table lookup for signals
You can also load '\$0' in a float object and send it to a message that works like a send to send messages to an array., f 40
click to set name
You can use "\$0" in an array name and if you need to set the array name you can load it in a symbol object , since "\$0" doesn't work in messages., f 70
<- array with local name, f 13
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 70
open subpatch to see how to deal with '\$0', f 22
- non-interpolating table lookup for signals.
set <list> -
signal(s) -
1) list - sets table names to read from.
value(s) of index input from given table(s).
set the table names. No argument unsets the object. Setting the table names also sets the number of channels., f 57
signal(s) -
sets index(es) for table(s).
<= click
<-- click to open examples.
See also and the "array" examples from the section 2 of Pd's tutorial:, f 39
DSP on/off
[tabread~] looks up values from named arrays. Incoming values are truncated to the next lower integer , and values out of bounds get the nearest (first or last) point., f 87
mutichannel signal support ------>, f 20
DSP on/off
The number of channels in [tabread~] depends on the maximum of input channels and given tables. If both are of the same size , each input signal corresponds to an index of a given table. In case the numbers mismatch , the smaller wraps around until reaching the number of the bigger one (like [*~] and other math objects). This is especially useful when you have a single input to read from many tables. The "set" message resets the table names and can change the number of signals in the output. Note that the arrays do not need to be of the same length and that you can repeat array names., f 66
no argument unsets the object, f 30
updated for Pd version 0.56

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom [0–10]
└─▶ sig~  (inlet 0: Zahl)
    └─▶ tabread~ tabread-ex  (inlet 0: Index (Signal))
        └─▶ snapshot~  (inlet 0: Signal)
            └─▶ floatatom  (inlet 0: Wert)

msg „set tabread-ex“
└─▶ tabread~ tabread-ex  (inlet 0: Index (Signal))

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)

loadbang
└─▶ metro 200  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ s bang  (inlet 0: Nachricht)

r bang
└─▶ snapshot~  (inlet 0: Signal)

msg „set“
└─▶ tabread~ tabread-ex  (inlet 0: Index (Signal))
```

