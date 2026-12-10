# test-obj4

Pure Data documentation (doc) / 6.externs · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj4.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj4.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/6.externs/test-obj4.pd.txt#L1>

_3 Objekte · 2 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom #0
└─▶ obj4 34  (inlet 0: Wert)
    └─▶ floatatom #1  (inlet 0: Wert)
```

