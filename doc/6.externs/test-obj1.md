# test-obj1

Pure Data documentation (doc) / 6.externs · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj1.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj1.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj1.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 3 |
| Verbindungen | 2 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „5“
└─▶ obj1  (inlet 0: Wert)

msg „rats“
└─▶ obj1  (inlet 0: Wert)
```

## Objekte

- `5`
- `rats`
- `obj1`

