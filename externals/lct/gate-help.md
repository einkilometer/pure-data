# gate-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate-help.pd.txt#L1>

_10 Objekte · 5 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

0 = never , 1 = always
0.5 = half the time
Probabilistically let meesages through or not
Arg 1 is likelihood value

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ gate 0.5  (inlet 0: Bang)
        └─▶ bng  (inlet 0: beliebige Nachricht → Bang)

tgl „Toggle“
└─▶ gate 0.5  (inlet 1: Wahrscheinlichkeit 0..1)

floatatom „Probability_(0-1)“ [0–1]
└─▶ gate 0.5  (inlet 1: Wahrscheinlichkeit 0..1)
```

