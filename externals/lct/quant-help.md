# quant-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/quant-help.pd.txt#L1>

_9 Objekte · 6 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

pitch class list
Pitch Quantise

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ metro 400  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ random 127  (inlet 0: Bang (heiß))
        └─▶ floatatom #2  (inlet 0: Wert)
            └─▶ quant 0 2 3 7 9  (inlet 0: Pitch)
                └─▶ floatatom #4  (inlet 0: Wert)

msg „0 2 4 5 7 9 11“
└─▶ quant 0 2 3 7 9  (inlet 1: Tonklassenliste)
```

