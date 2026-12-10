# preset

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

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

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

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

