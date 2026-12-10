# sendnumber

Pure Data documentation (doc) / 2.control.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/sendnumber.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/sendnumber.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/2.control.examples/sendnumber.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 7 |
| Verbindungen | 2 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

For obvious reasons you might not want to call a patch as an abstraction from itself., f 61
In this case \$1 is a number you can specify and \$2 is a "send" destination., f 61
This window is used by 12.PART2.subpatch.pd to demonstrate the abstraction mechanism in Pd. If you've opened this window directly , you might also want to open the other one to see how it's used., f 61
When you call an abstraction by typing , say , "sendnumber 1 x" in an object box. The subpatch can access the values of the creation arguments (1 and x) as "\$1" and "\$2" inside object boxes. Typing \$1 inside a message box serves a different purpose (refer back to 10.more.messages for details)., f 61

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
└─▶ float \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ send \$2  (inlet 0: Nachricht)
```

## Objekte

- `inlet`
- `float \$1`
- `send \$2`

