# savestate-ex2

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex2.pd.txt#L1>

_31 Objekte · 24 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

This is an abstraction used by the [savestate] help file.
freq list
amp list
We're using [text] as a hint to store multiple lists.
Another hint is that you can saved/restore one or more [text] objects by using [text tolist] and [text fromlist].
This abstraction is merely for didactical purposes and doesn't do anything. This example shows how you can store multiple lists in a [savestate] object. A good practice is to differentiate the lists and use [route] to send them to the right place., f 60
Another thing we have in this example is that this abstraction communicates with the parent patch by sending values to it. But since [savestate] outputs saved data before any outside connections are made we use [loadbang] objects to send messages to objects elsewhere in the owning patch at load time once the entire owning patch is loaded.

## Ablauf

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

