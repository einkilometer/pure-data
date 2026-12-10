# beat-maker

Pure Data documentation (doc) / 4.data.structures · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/beat-maker.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/beat-maker.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/beat-maker.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 19 |
| Verbindungen | 22 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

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
└─▶ bng #18  (inlet 0: beliebige Nachricht → Bang)
    └─▶ t b b  (inlet 0: Wert)
        ├─▶ until  (inlet 0: Anzahl)
        │   └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        │       ├─▶ + 1  (inlet 0: Wert (heiß))
        │       │   ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       │   └─▶ sel  (inlet 0: Wert)
        │       │       └─▶ until  (inlet 1: Start-Bang)
        │       └─▶ t f f  (inlet 0: Wert)
        │           ├─▶ pack f \$1 \$2  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │           │   └─▶ expr 40 + 100 * $f1/$f2  (inlet 0: variabler Eingang 1)
        │           │       └─▶ pack f \$3 f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │           └─▶ pack f \$2  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │               └─▶ expr 1 + (($f1 % $f2) == 0)  (inlet 0: variabler Eingang 1)
        │                   └─▶ pack f \$3 f  (inlet 2: Wert 3 (kalt))
        └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
            └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

loadbang
└─▶ bng #10  (inlet 0: beliebige Nachricht → Bang)
    └─▶ expr \$1 * \$2 + 1  (inlet 0: variabler Eingang 1)
        ├─▶ sel  (inlet 1)
        └─▶ floatatom  (inlet 0: Wert)
```

## Objekte

- `until`
- `t b b`
- `f`
- `0`
- `+ 1`
- `t f f`
- `inlet`
- `expr 1 + (($f1 % $f2) == 0)`
- `\; add-rect \$1 \$2 \$3 10`
- `loadbang`
- `bng 19 250 50 0 empty empty empty 0 -6 0 8 #dfdfdf #000000 #000000` ×2
- `sel`
- `5 0 0 0 - - - 0`
- `expr \$1 * \$2 + 1`
- `expr 40 + 100 * $f1/$f2`
- `pack f \$3 f`
- `pack f \$1 \$2`
- `pack f \$2`

