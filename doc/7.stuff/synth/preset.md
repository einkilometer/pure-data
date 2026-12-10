# preset

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/preset.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/preset.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/preset.pd.txt#L1>

_21 Objekte · 25 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng „store“
└─▶ t b b b  (inlet 0: Wert)
    ├─▶ symbol \$1.txt #6  (inlet 0: Symbol)
    │   └─▶ msg „write \$1 cr“  (inlet 0: Bang löst Ausgabe aus)
    │       └─▶ textfile  (inlet 0: Dateiname)
    │           ├─▶ msg „; \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
    │           ├─▶ print preset value  (inlet 0: beliebige Nachricht)
    │           └─▶ until  (inlet 1: Start-Bang)
    │               └─▶ textfile  (inlet 0: Dateiname)
    ├─▶ f 0  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ spigot  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
    │       └─▶ textfile  (inlet 0: Dateiname)
    ├─▶ msg „-record-“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ s \$2-in  (inlet 0: Nachricht)
    ├─▶ msg „clear“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ textfile  (inlet 0: Dateiname)
    └─▶ f 1  (inlet 0: setzen und ausgeben (heiß))
        └─▶ spigot  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))

bng „recall“
└─▶ t b b  (inlet 0: Wert)
    ├─▶ until  (inlet 0: Anzahl)
    └─▶ msg „rewind“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ textfile  (inlet 0: Dateiname)

loadbang
└─▶ symbol \$1.txt #7  (inlet 0: Symbol)
    └─▶ msg „read \$1 cr“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ textfile  (inlet 0: Dateiname)

r \$2-out
└─▶ spigot  (inlet 0: Nachricht)
```

