# preset

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/preset.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/preset.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/preset.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 21 |
| Verbindungen | 25 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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
    │           ├─▶ msg „; \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
    │           ├─▶ print preset value  (inlet 0: beliebige Nachricht)  … bereits oben
    │           └─▶ until  (inlet 1: Start-Bang)  … bereits oben
    ├─▶ msg „-record-“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ s \$2-in  (inlet 0: Nachricht)
    ├─▶ msg „clear“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ textfile  (inlet 0: Dateiname)
    │       ├─▶ msg „; \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
    │       ├─▶ print preset value  (inlet 0: beliebige Nachricht)  … bereits oben
    │       └─▶ until  (inlet 1: Start-Bang)  … bereits oben
    └─▶ f 1  (inlet 0: setzen und ausgeben (heiß))
        └─▶ spigot  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
            └─▶ textfile  (inlet 0: Dateiname)  … bereits oben

bng „recall“
└─▶ t b b  (inlet 0: Wert)
    ├─▶ until  (inlet 0: Anzahl)
    │   └─▶ textfile  (inlet 0: Dateiname)  … bereits oben
    └─▶ msg „rewind“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ textfile  (inlet 0: Dateiname)
            ├─▶ msg „; \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
            ├─▶ print preset value  (inlet 0: beliebige Nachricht)  … bereits oben
            └─▶ until  (inlet 1: Start-Bang)  … bereits oben

loadbang
└─▶ symbol \$1.txt #7  (inlet 0: Symbol)
    └─▶ msg „read \$1 cr“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ textfile  (inlet 0: Dateiname)
            ├─▶ msg „; \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
            ├─▶ print preset value  (inlet 0: beliebige Nachricht)  … bereits oben
            └─▶ until  (inlet 1: Start-Bang)  … bereits oben

r \$2-out
└─▶ spigot  (inlet 0: Nachricht)
    └─▶ textfile  (inlet 0: Dateiname)  … bereits oben
```

## Objekte

- `textfile`
- `bng 17 250 50 0 empty empty store 20 9 0 10 #dfdfdf`
- `bng 17 250 50 0 empty empty recall 20 9 0 10 #dfdfdf`
- `t b b b`
- `clear`
- `-record-`
- `symbol \$1.txt` ×2
- `loadbang`
- `read \$1 cr`
- `write \$1 cr`
- `until`
- `\; \$1 \$2`
- `s \$2-in`
- `r \$2-out`
- `t b b`
- `rewind`
- `spigot`
- `f 1`
- `f 0`
- `print preset value`

