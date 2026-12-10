# dollarsign2

Pure Data documentation (doc) / 2.control.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign2.pd.txt#L1>

_37 Objekte · 22 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

This may sound inconsistent , but it's not--object and message boxes are both actually messages , but in the case of the Object box the message is passed at creation time , and for the Message box , at message time.
Then if you wish , connect to a message box as in:
For messages combining more than one creation argument try:
This is an abstraction used in example 14 , "dollarsigns".
In object boxes , dollar signs refer to the abstraction's creation arguments. In Messages , they change dynamically:
So how do you put creation arguments in messages? Use [float] and [symbol] as shown:
You can also use [pdcontrol] , which is better suited for abstractions that can take different numbers of arguments that come out as a list:
<-- click

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #2
└─▶ msg „blah \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ print #3  (inlet 0: beliebige Nachricht)

msg „args“
└─▶ pdcontrol  (inlet 0: Befehl)
    └─▶ listbox  (inlet 0: Liste)
        └─▶ list prepend six  (inlet 0: beliebige Nachricht)
            └─▶ list trim  (inlet 0: beliebige Nachricht)
                └─▶ print #26  (inlet 0: beliebige Nachricht)

bng #33
└─▶ float \$2 #7  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #8  (inlet 0: Wert)

bng #34
└─▶ symbol \$1 #6  (inlet 0: Symbol)
    └─▶ symbolatom  (inlet 0: Symbol)

bng #35
└─▶ float \$2 #10  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #28  (inlet 0: Wert)
        └─▶ msg „five \$1“  (inlet 0: Bang löst Ausgabe aus)
            └─▶ print #13  (inlet 0: beliebige Nachricht)

bng #36
└─▶ trigger bang bang  (inlet 0: Wert)
    ├─▶ symbol \$1 #14  (inlet 0: Symbol)
    │   └─▶ pack symbol float  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       └─▶ msg „six \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
    │           └─▶ print #18  (inlet 0: beliebige Nachricht)
    └─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
        └─▶ pack symbol float  (inlet 1: Wert 2 (kalt))
```

