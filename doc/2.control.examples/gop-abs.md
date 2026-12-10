# gop-abs

Pure Data documentation (doc) / 2.control.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/gop-abs.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/gop-abs.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/gop-abs.pd.txt#L1>

_11 Objekte · 5 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

The properties window can also set the size of the graph in the “Range and Size” section.
This is an abstraction with "graph on parent". Right click into an empty spot on the patch and choose "properties" as one of the ways to access this option. Another way is right clicking on the abstraction in the parent window. Note that this abstraction is also set to hide its name and arguments in the parent patch.
Check the help file of [pdcontrol] object that offers an alternative way to load arguments. This abstraction has the arguments "17 1 hi" as you can see on the top of the patch window. The advantage is that this allows you to manage a variable number of arguments , so it can get lists of any size.
Graph on parent, f 8
<-----------------

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ listbox  (inlet 0: Liste)
    └─▶ outlet  (inlet 0: Wert)

loadbang
└─▶ msg „args“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ pdcontrol  (inlet 0: Befehl)
        └─▶ listbox  (inlet 0: Liste)
```

