# clone-abs-d

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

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

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
├─▶ floatatom  (inlet 0: Wert)
│   └─▶ sig~  (inlet 0: Zahl)
│       └─▶ outlet~  (inlet 0: Audiosignal)
└─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ savestate  (inlet 0: Bang (speichern))
    │   ├─▶ floatatom  (inlet 0: Wert)
    │   │   └─▶ sig~  (inlet 0: Zahl)  … bereits oben
    │   └─▶ f  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom  (inlet 0: Wert)
        └─▶ sig~  (inlet 0: Zahl)  … bereits oben
```

## Objekte

- `outlet~`
- `savestate`
- `f`
- `sig~`
- `inlet`
- `5 0 0 0 - - - 0`

