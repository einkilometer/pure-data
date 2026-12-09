# test-obj3

Pure Data documentation (doc) / 6.externs · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj3.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj3.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj3.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 4 |
| Verbindungen | 3 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #1
└─▶ obj3  (inlet 0: Wert)
    └─▶ floatatom #3  (inlet 0: Wert)

floatatom #2
└─▶ obj3  (inlet 1)
    └─▶ floatatom #3  (inlet 0: Wert)  … bereits oben
```

## Objekte

- `obj3`
- `3 0 0 0 - - -` ×3

