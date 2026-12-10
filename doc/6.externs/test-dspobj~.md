# test-dspobj~

Pure Data documentation (doc) / 6.externs · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-dspobj~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-dspobj~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-dspobj~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 6 |
| Verbindungen | 4 |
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

msg „bang“
└─▶ print~  (inlet 0: Signal)

floatatom
└─▶ sig~ 0  (inlet 0: Zahl)
    └─▶ dspobj~  (inlet 0: Signal)
        └─▶ print~  (inlet 0: Signal)
```

## Objekte

- `dspobj~`
- `sig~ 0`
- `bang`
- `print~`
- `0 0 0 0 - - -`
- `\; pd dsp 1`

