# gate~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~.pd.txt#L1>

_14 Objekte · 13 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet prob
└─▶ * 100  (inlet 0: Wert (heiß))
    └─▶ floatatom „Thresh“ [0–100]  (inlet 0: Wert)
        └─▶ < 100  (inlet 1: Vergleichswert (kalt))
            └─▶ msg „\$1 10“  (inlet 0: Bang löst Ausgabe aus)
                └─▶ line~  (inlet 0: Zielwert)
                    └─▶ *~  (inlet 1: Faktor)
                        └─▶ outlet~  (inlet 0: Audiosignal)

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ * 100  (inlet 0: Wert (heiß))

inlet~
└─▶ *~  (inlet 0: Signal)

inlet
└─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ random 100  (inlet 0: Bang (heiß))
        └─▶ < 100  (inlet 0: Wert (heiß))
```

