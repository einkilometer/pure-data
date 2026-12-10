# scalar-object-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/scalar-object-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/scalar-object-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/scalar-object-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 72 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 4 |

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

- `5 0 0 0 - - - 0` ×4
- `read scalar-object-help.txt`
- `r scalar-send` ×2
- `struct scalar-template float x float y`
- `drawpolygon 0 3 0 0 0 30 30 30 30 0 0 0`
- `set scalar-template x y`
- `send scalar-send`
- `scalar define -k scalar-template`
- `get scalar-template x y` ×2
- `scalar define` ×3
- `cnv 1 700 1 empty empty empty 8 12 0 13 #000000 #000000 0`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty args: 8 12 0 13 #7c7c7c #000000 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `t b f`
- `5 0 500 0 - - - 0` ×2
- `text`
- `scalar` ×2
- `array`
- `list`
- `cnv 1 590 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `get`
- `set`
- `getsize`
- `setsize`
- `element`
- `pointer`
- `struct`

