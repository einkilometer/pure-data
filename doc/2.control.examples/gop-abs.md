# gop-abs

Pure Data documentation (doc) / 2.control.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/gop-abs.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/gop-abs.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/gop-abs.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 5 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

The properties window can also set the size of the graph in the “Range and Size” section.
This is an abstraction with "graph on parent". Right click into an empty spot on the patch and choose "properties" as one of the ways to access this option. Another way is right clicking on the abstraction in the parent window. Note that this abstraction is also set to hide its name and arguments in the parent patch.
Check the help file of [pdcontrol] object that offers an alternative way to load arguments. This abstraction has the arguments "17 1 hi" as you can see on the top of the patch window. The advantage is that this allows you to manage a variable number of arguments , so it can get lists of any size.
Graph on parent, f 8
<-----------------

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

inlet
└─▶ listbox  (inlet 0: Liste)
    └─▶ outlet  (inlet 0: Wert)

loadbang
└─▶ msg „args“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ pdcontrol  (inlet 0: Befehl)
        └─▶ listbox  (inlet 0: Liste)
```

## Objekte

- `inlet`
- `outlet`
- `pdcontrol`
- `args`
- `loadbang`
- `8 0 0 0 - - - 16`

