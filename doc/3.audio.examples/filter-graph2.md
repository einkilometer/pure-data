# filter-graph2

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/filter-graph2.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 59 |
| Verbindungen | 57 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

test sinusoid:
cos
sin
output of filter
we're testing
index and time to next step
----- from filter-graph1's 3 outlets: -------
clear filters
to start
check if any table
is specified for phase
(don't compute it if
not.)
1: table name for frequency response
creation arguments:
2 (optional): table name for phase response
cutoff freq. for low-pass filters, f 16
[filter-graph2]: measures frequency and phase response of a filter , which should be driven by a [filter-graph1] object. We need the three outputs of filter-graph1 , plus the filter output., f 64

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ unpack  (inlet 0: Liste)
    ├─▶ sel 0  (inlet 0: Wert)
    │   ├─▶ - 1  (inlet 0: Wert (heiß))
    │   │   └─▶ t b f b  (inlet 0: Wert)
    │   │       ├─▶ t b b #2  (inlet 0: Wert)
    │   │       │   ├─▶ snapshot~ #4  (inlet 0: Signal)
    │   │       │   │   └─▶ t f f b  (inlet 0: Wert)
    │   │       │   │       ├─▶ expr sqrt($f1*$f1 + $f2*$f2)/$f3  (inlet 0: variabler Eingang 1)
    │   │       │   │       ├─▶ swap  (inlet 0: Wert A)
    │   │       │   │       └─▶ f #28  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ snapshot~ #5  (inlet 0: Signal)
    │   │       │       ├─▶ expr sqrt($f1*$f1 + $f2*$f2)/$f3  (inlet 1: variabler Eingang 2)
    │   │       │       │   └─▶ t f b #24  (inlet 0: Wert)
    │   │       │       └─▶ * -1  (inlet 0: Wert (heiß))
    │   │       │           └─▶ swap  (inlet 1: Wert B)
    │   │       ├─▶ f #17  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   │       │   └─▶ tabwrite \$1  (inlet 1: Wert)
    │   │       ├─▶ f #21  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   │       │   └─▶ tabwrite \$2  (inlet 1: Wert)
    │   │       └─▶ t b b #12  (inlet 0: Wert)
    │   │           ├─▶ symbol \$2  (inlet 0: Symbol)
    │   │           │   └─▶ sel symbol, f 11  (inlet 0: Wert)
    │   │           │       ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    │   │           │       └─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │   │           └─▶ symbol  (inlet 0: Symbol)
    │   │               └─▶ sel symbol, f 11  (inlet 1)
    │   │                   ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
    │   │                   └─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
    │   └─▶ b  (inlet 0: beliebige Nachricht → Bang)
    │       ├─▶ butterworth3~ 80 100000 0 #6  (inlet 4)
    │       │   └─▶ snapshot~ #5  (inlet 0: Signal)
    │       │       ├─▶ expr sqrt($f1*$f1 + $f2*$f2)/$f3  (inlet 1: variabler Eingang 2)  … bereits oben
    │       │       └─▶ * -1  (inlet 0: Wert (heiß))  … bereits oben
    │       └─▶ butterworth3~ 80 100000 0 #53  (inlet 4)
    │           └─▶ snapshot~ #4  (inlet 0: Signal)
    │               └─▶ t f f b  (inlet 0: Wert)  … bereits oben
    └─▶ expr 10000/$f1  (inlet 0: variabler Eingang 1)
        └─▶ floatatom #55  (inlet 0: Wert)
            ├─▶ butterworth3~ 80 100000 0 #53  (inlet 1: Frequenz)
            │   └─▶ snapshot~ #4  (inlet 0: Signal)  … bereits oben
            └─▶ butterworth3~ 80 100000 0 #6  (inlet 1: Frequenz)
                └─▶ snapshot~ #5  (inlet 0: Signal)  … bereits oben

inlet~ #18
├─▶ *~ #0  (inlet 0: Signal)
│   └─▶ butterworth3~ 80 100000 0 #53  (inlet 0: Signal)
│       └─▶ snapshot~ #4  (inlet 0: Signal)  … bereits oben
└─▶ env~ 2048  (inlet 0: Signal)
    └─▶ f #28  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ dbtopow  (inlet 0: dB)
            └─▶ expr sqrt($f1*$f1 + $f2*$f2)/$f3  (inlet 2)
                └─▶ t f b #24  (inlet 0: Wert)  … bereits oben

inlet~ #19
└─▶ *~ #1  (inlet 0: Signal)
    └─▶ butterworth3~ 80 100000 0 #6  (inlet 0: Signal)
        └─▶ snapshot~ #5  (inlet 0: Signal)  … bereits oben

inlet~ #20
├─▶ *~ #1  (inlet 1: Faktor)
│   └─▶ butterworth3~ 80 100000 0 #6  (inlet 0: Signal)  … bereits oben
└─▶ *~ #0  (inlet 1: Faktor)
    └─▶ butterworth3~ 80 100000 0 #53  (inlet 0: Signal)  … bereits oben
```

## Objekte

- `*~` ×2
- `t b b` ×2
- `atan2`
- `snapshot~` ×2
- `butterworth3~ 80 100000 0` ×2
- `inlet`
- `expr $f1 + 6.283 * ($f1 < -0.01)`
- `t b f b`
- `symbol \$2`
- `symbol`
- `0`
- `1`
- `sel symbol, f 11`
- `5 0 0 0 - - - 0` ×2
- `f` ×3
- `inlet~` ×3
- `spigot`
- `t f b` ×2
- `tabwrite \$1`
- `tabwrite \$2`
- `env~ 2048`
- `t f f b`
- `dbtopow`
- `expr sqrt($f1*$f1 + $f2*$f2)/$f3`
- `sel 0`
- `- 1`
- `unpack`
- `expr 10000/$f1`
- `swap`
- `* -1`
- `b`

