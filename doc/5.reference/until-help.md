# until-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/until-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/until-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/until-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 33 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

start
start limited to 3 iterations
<= click
NONE, f 52
bang - bangs in a loop., f 49
bang - start loop until a bang reaches the right inlet.
bang - stops the loop.
- bang loop mechanism.
float - set number of iterations in the loop and start it.
WARNING: if you bang an [until] which doesn't have a stopping mechanism , Pd goes into an infinite loop and freezes!
updated for Pd version 0.41
- bang loop mechanism
When receiving a bang at the left inlet , [until] starts a loop in which it outputs "bang" until its right inlet gets a bang which stops it., f 54
If you send [until] a number instead of a bang , it iterates that number of times (if a bang to the right inlet doesn't stop it first). 0 or negative numbers are ignored., f 53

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

msg „3“
└─▶ until #1  (inlet 0: Anzahl)
    └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        ├─▶ + 1  (inlet 0: Wert (heiß))
        │   └─▶ mod 10  (inlet 0: Wert (heiß))
        │       ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       └─▶ sel 0  (inlet 0: Wert)
        │           └─▶ until #1  (inlet 1: Start-Bang)
        └─▶ print until  (inlet 0: beliebige Nachricht)

bng
└─▶ until #1  (inlet 0: Anzahl)
```

## Objekte

- `until` ×3
- `3`
- `f`
- `+ 1`
- `sel 0`
- `mod 10`
- `cnv 1 400 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `print until`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`

