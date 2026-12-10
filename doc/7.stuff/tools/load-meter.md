# load-meter

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/load-meter.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/load-meter.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/load-meter.pd.txt#L1>

_10 Objekte · 8 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

CPU load in percent
<-- on/off

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

loadbang
└─▶ tgl  (inlet 0: 0/1)
    └─▶ metro 1000  (inlet 0: Start/Stopp (ungleich 0 startet))
        └─▶ t b b  (inlet 0: Wert)
            ├─▶ cputime  (inlet 0: Bang)
            │   └─▶ int  (inlet 0: setzen und ausgeben (heiß))
            │       └─▶ * 0.1  (inlet 0: Wert (heiß))
            │           └─▶ floatatom  (inlet 0: Wert)
            └─▶ cputime  (inlet 1)
```

