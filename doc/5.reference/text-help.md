# text-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/text-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/text-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/text-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 20 |
| Verbindungen | 0 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

comment
updated for Pd version 0.52
comment
NONE, f 6
NONE, f 6
NONE, f 6
- write text for comments.
<= click
This is Pd's help window for comments , which don't do anything , have no inlet/outlets or arguments. As other objects in Pd , you can resize the line length by adjusting the size in edit mode. If you use semicolons ; lines ; get ; broken., f 63
- write text for comments
see also:
Note that floats are parsed not as symbols are represented with the '%g' format and its default precision , check the help file of [makefilename] for details on how that works., f 63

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
(keine Quellen mit ausgehenden Kanten gefunden)
```

## Objekte

- `cnv 1 475 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 350 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 350 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 350 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 350 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `makefilename`

