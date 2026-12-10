# modrand-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pd.txt#L1>

_12 Objekte · 9 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

When the input modulo is 0 then bang a random outlet
Argumnets: Mod value , Max rand value (1-4)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    └─▶ floatatom „Input“  (inlet 0: Wert)
        └─▶ modrand 4 4  (inlet 0: Zählerwert)
            ├─▶ bng #1  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)
            └─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)

floatatom „Modulo“ [0–100]
└─▶ modrand 4 4  (inlet 1)

floatatom „Number“
└─▶ modrand 4 4  (inlet 2)
```

