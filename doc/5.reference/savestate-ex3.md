# savestate-ex3

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex3.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex3.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex3.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 33 |
| Verbindungen | 29 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

freq list
amp list
The thing is that the [savestate] objects aren't differentiated. In this example both will output a collection of lists sent to both objects., f 34
Hence , it is a good idea to tag and route the lists differently. Here we prepend "amp" or "freq" to tag the lists., f 34
You can use multiple [savestate] objects instead of sending multiple lists to a single one., f 35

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

loadbang
└─▶ t b b  (inlet 0: Wert)
    ├─▶ list #10  (inlet 0: beliebige Nachricht)
    │   └─▶ outlet #12  (inlet 0: Wert)
    └─▶ list #5  (inlet 0: beliebige Nachricht)
        └─▶ outlet #9  (inlet 0: Wert)

r \$0-set-amp
└─▶ listbox #2  (inlet 0: Liste)
    └─▶ t b l #8  (inlet 0: Wert)
        ├─▶ list #5  (inlet 0: beliebige Nachricht)
        ├─▶ list #5  (inlet 1)
        └─▶ s \$0-amp  (inlet 0: Nachricht)

r \$0-set-freq
└─▶ listbox #1  (inlet 0: Liste)
    └─▶ t b l #11  (inlet 0: Wert)
        ├─▶ list #10  (inlet 0: beliebige Nachricht)
        ├─▶ list #10  (inlet 1)
        └─▶ s \$0-freq  (inlet 0: Nachricht)

r \$0-amp
└─▶ list prepend amp  (inlet 0: beliebige Nachricht)
    └─▶ list #17  (inlet 1)
        └─▶ savestate #0  (inlet 0: Bang (speichern))
            ├─▶ list trim #13  (inlet 0: beliebige Nachricht)
            │   └─▶ route amp  (inlet 0: Liste)
            │       └─▶ s \$0-set-amp  (inlet 0: Nachricht)
            └─▶ list #17  (inlet 0: beliebige Nachricht)

r \$0-freq
└─▶ list prepend freq  (inlet 0: beliebige Nachricht)
    └─▶ list #24  (inlet 1)
        └─▶ savestate #22  (inlet 0: Bang (speichern))
            ├─▶ list trim #23  (inlet 0: beliebige Nachricht)
            │   └─▶ route freq  (inlet 0: Liste)
            │       └─▶ s \$0-set-freq  (inlet 0: Nachricht)
            └─▶ list #24  (inlet 0: beliebige Nachricht)
```

## Objekte

- `savestate` ×2
- `12 0 0 0 - - - 0` ×2
- `list` ×4
- `loadbang`
- `t b b`
- `t b l` ×2
- `outlet` ×2
- `list trim` ×2
- `s \$0-set-amp`
- `r \$0-set-amp`
- `r \$0-set-freq`
- `s \$0-amp`
- `list prepend amp`
- `r \$0-amp`
- `route amp`
- `s \$0-freq`
- `r \$0-freq`
- `route freq`
- `s \$0-set-freq`
- `list prepend freq`

