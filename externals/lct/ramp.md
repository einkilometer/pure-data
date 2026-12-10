# ramp

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp.pd.txt#L1>

_10 Objekte · 7 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

value
duration (ms)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #1
└─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ msg „\$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ line 0 1  (inlet 0: Zielwert)
            └─▶ outlet  (inlet 0: Wert)

inlet #4
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ pack  (inlet 1: Wert 2 (kalt))

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
```

