# pdcontrol-abs

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pdcontrol-abs.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pdcontrol-abs.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/pdcontrol-abs.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 4 |
| Verbindungen | 2 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is the abstraction for the pdcontrol help patch.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ pdcontrol  (inlet 0: Befehl)
    └─▶ outlet  (inlet 0: Wert)
```

## Objekte

- `inlet`
- `outlet`
- `pdcontrol`

