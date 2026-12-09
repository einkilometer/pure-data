# clone-abs-b

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-b.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-b.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-b.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 6 |
| Verbindungen | 4 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is an abstraction for the [clone] help patch. It performs amplitude modulation., f 31

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet~
└─▶ *~  (inlet 0: Signal)
    └─▶ *~ 0.5  (inlet 0: Signal)
        └─▶ outlet~  (inlet 0: Audiosignal)

osc~ 20
└─▶ *~  (inlet 1: Faktor)
    └─▶ *~ 0.5  (inlet 0: Signal)  … bereits oben
```

## Objekte

- `outlet~`
- `*~`
- `inlet~`
- `osc~ 20`
- `*~ 0.5`

