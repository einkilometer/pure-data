# add-trace

Pure Data documentation (doc) / 4.data.structures · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/add-trace.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/add-trace.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/4.data.structures/add-trace.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 43 |
| Verbindungen | 43 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

current trace
last trace in list
voice number
start new trace
newflag , pitch , db
add to trace
freq , amp , newflag
only add to trace
if one exists
This abstraction is used inside [clone] for the 17.partialtracer example and uses tracks information from [sigmund~] to create partial traces with data structures., f 35

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

r nframe
└─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ * 5  (inlet 0: Wert (heiß))
        └─▶ t f b  (inlet 0: Wert)
            ├─▶ append trace-template x y voiceno  (inlet 0: Wert)
            │   ├─▶ pointer  (inlet 1)
            │   │   └─▶ trigger pointer pointer, f 32  (inlet 0: Wert)
            │   │       ├─▶ getsize trace-template partial  (inlet 0: Zeiger)
            │   │       │   └─▶ t f f  (inlet 0: Wert)
            │   │       ├─▶ element trace-template partial #8  (inlet 1: Index)
            │   │       │   └─▶ set point-template y amp #10  (inlet 2: Wert)
            │   │       └─▶ setsize trace-template partial  (inlet 1: Anzahl)
            │   └─▶ trigger bang pointer  (inlet 0: Wert)
            │       ├─▶ msg „0“ #33  (inlet 0: Bang löst Ausgabe aus)
            │       │   └─▶ element trace-template partial #0  (inlet 0: Zeiger)
            │       │       └─▶ set point-template y amp #1  (inlet 2: Wert)
            │       ├─▶ s last-in-list  (inlet 0: Nachricht)
            │       └─▶ element trace-template partial #0  (inlet 1: Index)
            │           └─▶ set point-template y amp #1  (inlet 2: Wert)  … bereits oben
            └─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
                └─▶ append trace-template x y voiceno  (inlet 2)
                    ├─▶ pointer  (inlet 1)  … bereits oben
                    └─▶ trigger bang pointer  (inlet 0: Wert)  … bereits oben

r last-in-list
└─▶ append trace-template x y voiceno  (inlet 3)
    ├─▶ pointer  (inlet 1)  … bereits oben
    └─▶ trigger bang pointer  (inlet 0: Wert)  … bereits oben

inlet
└─▶ unpack f f f  (inlet 0: Liste)
    ├─▶ ftom  (inlet 0: Frequenz)
    │   └─▶ swap  (inlet 0: Wert A)
    │       ├─▶ pack f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       │   └─▶ route 0 1  (inlet 0: Liste)
    │       │       ├─▶ spigot  (inlet 0: Nachricht)
    │       │       │   └─▶ t l b  (inlet 0: Wert)
    │       │       │       ├─▶ set point-template y amp #10  (inlet 0: Zeiger)
    │       │       │       └─▶ pointer  (inlet 0: Zeiger)
    │       │       ├─▶ trigger list bang  (inlet 0: Wert)
    │       │       │   ├─▶ set point-template y amp #1  (inlet 0: Zeiger)
    │       │       │   └─▶ f  (inlet 0: setzen und ausgeben (heiß))
    │       │       │       └─▶ * 5  (inlet 0: Wert (heiß))  … bereits oben
    │       │       └─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │       │           └─▶ spigot  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
    │       │               └─▶ t l b  (inlet 0: Wert)  … bereits oben
    │       └─▶ pack f f f  (inlet 1: Wert 2 (kalt))
    │           └─▶ route 0 1  (inlet 0: Liste)  … bereits oben
    ├─▶ rmstodb  (inlet 0: Amplitude)
    │   └─▶ pack f f f  (inlet 2: Wert 3 (kalt))
    │       └─▶ route 0 1  (inlet 0: Liste)  … bereits oben
    └─▶ swap  (inlet 1: Wert B)
        ├─▶ pack f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
        └─▶ pack f f f  (inlet 1: Wert 2 (kalt))  … bereits oben

r add-trace-clear
└─▶ msg „0“ #38  (inlet 0: Bang löst Ausgabe aus)
    └─▶ spigot  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
        └─▶ t l b  (inlet 0: Wert)  … bereits oben
```

## Objekte

- `element trace-template partial` ×2
- `set point-template y amp` ×2
- `r nframe`
- `pointer`
- `getsize trace-template partial`
- `+ 1`
- `setsize trace-template partial`
- `t f f`
- `s last-in-list`
- `r last-in-list`
- `* 5`
- `f`
- `f \$1`
- `t f b`
- `ftom`
- `swap`
- `rmstodb`
- `route 0 1`
- `t l b`
- `append trace-template x y voiceno`
- `trigger list bang`
- `trigger bang pointer`
- `pack f f f`
- `trigger pointer pointer, f 32`
- `unpack f f f`
- `0` ×2
- `inlet`
- `r add-trace-clear`
- `spigot`
- `1`

