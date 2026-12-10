# data-array

Pure Data documentation (doc) / 4.data.structures · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/data-array.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/data-array.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/data-array.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 31 |
| Verbindungen | 36 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

pointer input
new y value, f 5
new w value, f 5
time to ramp to new values, f 13
This is an abstraction used in the sequencer example and loaded inside the [voice] abstraction. Here we take a pointer to a scalar and sequence an array belonging to it , either the amplitude or the frequency (depending on the value of argument). Both arrays have x , y and w parameters. The array for amplitude does not use the y value , which represents pitch in the pitch array. The 'x' parameter is a time stamp and 'w' (width) is the amplitude value for the mplitude array and bandwidth for the pitch araay., f 78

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

r delay-multiplier
└─▶ *  (inlet 1: Faktor (kalt))
    ├─▶ outlet #12  (inlet 0: Wert)
    └─▶ delay  (inlet 0: Bang)
        └─▶ f  (inlet 0: setzen und ausgeben (heiß))
            ├─▶ + 1  (inlet 0: Wert (heiß))
            │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ select  (inlet 0: Wert oder Symbol)
                └─▶ element template-event \$1, f 17 #19  (inlet 0: Zeiger)
                    └─▶ get template-\$1 y w x  (inlet 0: Zeiger)
                        ├─▶ outlet #11  (inlet 0: Wert)
                        ├─▶ outlet #13  (inlet 0: Wert)
                        └─▶ t f f  (inlet 0: Wert)
                            ├─▶ -  (inlet 1: Subtrahend (kalt))
                            └─▶ -  (inlet 0: Wert (heiß))

inlet
└─▶ trigger bang bang pointer bang, f 42  (inlet 0: Wert)
    ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ msg „0“ #4  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ element template-event \$1, f 17 #21  (inlet 0: Zeiger)
    │       └─▶ get template-\$1 y w  (inlet 0: Zeiger)
    │           ├─▶ outlet #11  (inlet 0: Wert)
    │           └─▶ t f b  (inlet 0: Wert)
    │               ├─▶ outlet #13  (inlet 0: Wert)
    │               └─▶ msg „0“ #18  (inlet 0: Bang löst Ausgabe aus)
    │                   └─▶ outlet #12  (inlet 0: Wert)
    ├─▶ element template-event \$1, f 17 #19  (inlet 1: Index)
    ├─▶ element template-event \$1, f 17 #21  (inlet 1: Index)
    ├─▶ getsize template-event \$1, f 17  (inlet 0: Zeiger)
    │   └─▶ floatatom  (inlet 0: Wert)
    │       └─▶ select  (inlet 1)
    ├─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ msg „0“ #8  (inlet 0: Bang löst Ausgabe aus)
        └─▶ -  (inlet 1: Subtrahend (kalt))
            └─▶ *  (inlet 0: Wert (heiß))

r reset
└─▶ msg „stop“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ delay  (inlet 0: Bang)
```

## Objekte

- `0 0 0 0 - - - 0`
- `f`
- `+ 1`
- `1`
- `0` ×3
- `*`
- `t f f`
- `-`
- `r delay-multiplier`
- `inlet`
- `outlet` ×3
- `t f b`
- `select`
- `trigger bang bang pointer bang, f 42`
- `delay`
- `element template-event \$1, f 17` ×2
- `get template-\$1 y w x`
- `get template-\$1 y w`
- `getsize template-event \$1, f 17`
- `stop`
- `r reset`

