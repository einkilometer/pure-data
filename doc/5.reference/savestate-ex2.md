# savestate-ex2

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex2.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 31 |
| Verbindungen | 24 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is an abstraction used by the [savestate] help file.
freq list
amp list
We're using [text] as a hint to store multiple lists.
Another hint is that you can saved/restore one or more [text] objects by using [text tolist] and [text fromlist].
This abstraction is merely for didactical purposes and doesn't do anything. This example shows how you can store multiple lists in a [savestate] object. A good practice is to differentiate the lists and use [route] to send them to the right place., f 60
Another thing we have in this example is that this abstraction communicates with the parent patch by sending values to it. But since [savestate] outputs saved data before any outside connections are made we use [loadbang] objects to send messages to objects elsewhere in the owning patch at load time once the entire owning patch is loaded.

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
    ├─▶ list #11  (inlet 0: beliebige Nachricht)
    │   └─▶ outlet #13  (inlet 0: Wert)
    └─▶ list #6  (inlet 0: beliebige Nachricht)
        └─▶ outlet #10  (inlet 0: Wert)

r \$0-set-amp
└─▶ listbox #3  (inlet 0: Liste)
    └─▶ t b l #9  (inlet 0: Wert)
        ├─▶ list #6  (inlet 0: beliebige Nachricht)
        ├─▶ list #6  (inlet 1)
        └─▶ list prepend amp  (inlet 0: beliebige Nachricht)
            └─▶ Kommentar „text set \$0-data 0“  (inlet 0)

r \$0-set-freq
└─▶ listbox #2  (inlet 0: Liste)
    └─▶ t b l #12  (inlet 0: Wert)
        ├─▶ list #11  (inlet 0: beliebige Nachricht)
        ├─▶ list #11  (inlet 1)
        └─▶ list prepend freq  (inlet 0: beliebige Nachricht)
            └─▶ Kommentar „text set \$0-data 1“  (inlet 0)
```

## Objekte

- `savestate`
- `12 0 0 0 - - - 0` ×2
- `list` ×2
- `loadbang`
- `t b b`
- `t b l` ×2
- `outlet` ×2
- `text define \$0-data`
- `text set \$0-data 0`
- `list prepend amp`
- `text set \$0-data 1`
- `list prepend freq`
- `list trim`
- `route amp freq`
- `s \$0-set-freq`
- `s \$0-set-amp`
- `r \$0-set-amp`
- `r \$0-set-freq`
- `text sequence \$0-data`
- `line 0 \, bang`

