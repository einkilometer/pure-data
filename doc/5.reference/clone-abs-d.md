# clone-abs-d

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-d.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-d.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-d.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 7 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

A simple patch to show how each copy of the abstraction saves its own state with the [savestate] object., f 29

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
├─▶ floatatom  (inlet 0: Wert)
│   └─▶ sig~  (inlet 0: Zahl)
│       └─▶ outlet~  (inlet 0: Audiosignal)
└─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ savestate  (inlet 0: Bang (speichern))
    │   ├─▶ floatatom  (inlet 0: Wert)
    │   └─▶ f  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom  (inlet 0: Wert)
```

## Objekte

- `outlet~`
- `savestate`
- `f`
- `sig~`
- `inlet`
- `5 0 0 0 - - - 0`

