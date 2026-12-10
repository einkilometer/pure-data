# numset

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/numset.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/numset.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/numset.pd.txt#L1>

_17 Objekte · 16 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

r \$2-in
└─▶ route \$1 -record-  (inlet 0: Liste)
    ├─▶ s \$1-in #9  (inlet 0: Nachricht)
    └─▶ b  (inlet 0: beliebige Nachricht → Bang)
        └─▶ symbol \$1-in  (inlet 0: Symbol)
            └─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                └─▶ msg „add list \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
                    └─▶ s \$2-out  (inlet 0: Nachricht)

r \$1-out #10
├─▶ pack s f  (inlet 1: Wert 2 (kalt))
└─▶ outlet  (inlet 0: Wert)

r \$1-out #14
└─▶ f #12  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ savestate  (inlet 0: Bang (speichern))
        ├─▶ s \$1-in #13  (inlet 0: Nachricht)
        ├─▶ f #16  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ outlet  (inlet 0: Wert)
        └─▶ f #12  (inlet 0: setzen und ausgeben (heiß))

loadbang
└─▶ f #16  (inlet 0: setzen und ausgeben (heiß))
```

