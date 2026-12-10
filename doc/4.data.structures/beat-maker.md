# beat-maker

Pure Data documentation (doc) / 4.data.structures · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/beat-maker.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/beat-maker.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/beat-maker.pd.txt#L1>

_19 Objekte · 22 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ bng #18  (inlet 0: beliebige Nachricht → Bang)
    └─▶ t b b  (inlet 0: Wert)
        ├─▶ until  (inlet 0: Anzahl)
        │   └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        │       ├─▶ + 1  (inlet 0: Wert (heiß))
        │       │   ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       │   └─▶ sel  (inlet 0: Wert)
        │       │       └─▶ until  (inlet 1: Start-Bang)
        │       └─▶ t f f  (inlet 0: Wert)
        │           ├─▶ pack f \$1 \$2  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │           │   └─▶ expr 40 + 100 * $f1/$f2  (inlet 0: variabler Eingang 1)
        │           │       └─▶ pack f \$3 f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │           └─▶ pack f \$2  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │               └─▶ expr 1 + (($f1 % $f2) == 0)  (inlet 0: variabler Eingang 1)
        │                   └─▶ pack f \$3 f  (inlet 2: Wert 3 (kalt))
        └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
            └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))

loadbang
└─▶ bng #10  (inlet 0: beliebige Nachricht → Bang)
    └─▶ expr \$1 * \$2 + 1  (inlet 0: variabler Eingang 1)
        ├─▶ sel  (inlet 1)
        └─▶ floatatom  (inlet 0: Wert)
```

