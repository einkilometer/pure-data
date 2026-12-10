# realtime-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/realtime-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/realtime-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/realtime-help.pd.txt#L1>

_30 Objekte · 3 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

Output is in milliseconds
- ask OS for elapsed real time, f 18
updated for Pd version 0.33
output elapsed time. You can click multiple times since it was last reset., f 25
reset (set elapsed time to zero)
see also:
NONE
bang - reset (set elapsed time to zero)., f 43
- ask OS for elapsed real time, f 31
bang - output elapsed time., f 43
1) float - elapsed time in msec.
click =>
The [realtime] object measures elapsed real time , as measured by your operating system., f 50

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng #15
└─▶ realtime #3  (inlet 0: Bang)
    └─▶ floatatom  (inlet 0: Wert)

bng #17
└─▶ realtime #3  (inlet 1)
```

