# cputime-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cputime-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cputime-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/cputime-help.pd.txt#L1>

_41 Objekte · 11 Verbindungen · Tiefe 1 · 3 Canvas-Ebene(n)_

## Beschreibung

updated for Pd version 0.33
see also:
output elapsed time. You can click multiple times since it was last reset., f 25
reset (set elapsed time to zero)
NONE
bang - reset (set elapsed time to zero)., f 43
bang - output elapsed time., f 43
1) float - elapsed time in msec.
- measure CPU time/usage.
click =>
The [cputime] object measures elapsed CPU time , as measured by your operating system. It can be used measure CPU usage.
<-- on/off
This example measures CPU load in percentage. You can find this example as a tool in the 'media' menu as 'Load Meter'., f 46
Output in milliseconds
- measure CPU time/usage

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng #13
└─▶ cputime #1  (inlet 0: Bang)
    └─▶ floatatom  (inlet 0: Wert)

bng #14
└─▶ cputime #1  (inlet 1)
```

