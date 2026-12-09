# test-obj5

Pure Data documentation (doc) / 6.externs · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj5.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj5.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj5.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 2 |
| Verbindungen | 1 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „rats 4 5 6 tara tara boum boum“
└─▶ obj5 1 2 3 cis boom bah  (inlet 0: Wert)
```

## Objekte

- `obj5 1 2 3 cis boom bah`
- `rats 4 5 6 tara tara boum boum`

