# savestate-ex3

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex3.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex3.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex3.pd.txt#L1>

_33 Objekte · 29 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

freq list
amp list
The thing is that the [savestate] objects aren't differentiated. In this example both will output a collection of lists sent to both objects., f 34
Hence , it is a good idea to tag and route the lists differently. Here we prepend "amp" or "freq" to tag the lists., f 34
You can use multiple [savestate] objects instead of sending multiple lists to a single one., f 35

## Ablauf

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
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

