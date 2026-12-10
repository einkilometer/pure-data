# tempo-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pd.txt#L1>

_13 Objekte · 8 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Beat Length
Outputs a steady stream of bangs
at the set beats per minute
each beat length division (multiple)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl „Go“
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ floatatom „Counter“  (inlet 0: Wert)
    ├─▶ floatatom „ms“  (inlet 0: Wert)
    └─▶ bng „Bang“  (inlet 0: beliebige Nachricht → Bang)

msg „0.25“
└─▶ tempo 120 1  (inlet 2: Taktart (kalt))

floatatom „BPM“
└─▶ tempo 120 1  (inlet 1: BPM (kalt))

msg „1“
└─▶ tempo 120 1  (inlet 2: Taktart (kalt))
```

