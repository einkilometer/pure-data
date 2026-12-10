# dollarsign2

Pure Data documentation (doc) / 2.control.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/dollarsign2.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 37 |
| Verbindungen | 22 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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

## Objekte

- `send \$1`
- `+ \$2`
- `0 0 0 0 - - - 0`
- `print` ×4
- `blah \$1`
- `symbol \$1` ×2
- `float \$2` ×2
- `5 0 0 0 - - - 0` ×2
- `10 0 0 0 - - - 0`
- `five \$1`
- `f \$2`
- `pack symbol float`
- `six \$1 \$2`
- `trigger bang bang`
- `args`
- `pdcontrol`
- `list prepend six`
- `list trim`
- `15 0 0 0 - - - 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×4

