# clone-abs-a

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-a.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-a.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/clone-abs-a.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 19 |
| Verbindungen | 15 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is the abstraction for the clone help patch. It plays tones at pitches sent to its inlet., f 64
You can access the instance number within the patch., f 27
control data is preceded by instance number in [clone]'s output., f 25

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng
└─▶ float \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #8  (inlet 0: Wert)
        └─▶ print instance number  (inlet 0: beliebige Nachricht)

inlet
└─▶ route float bang  (inlet 0: Liste)
    ├─▶ t f b, f 7  (inlet 0: Wert)
    │   ├─▶ mtof  (inlet 0: MIDI-Note)
    │   │   └─▶ osc~  (inlet 0: Frequenz)
    │   │       └─▶ *~  (inlet 0: Signal)
    │   │           └─▶ outlet~  (inlet 0: Audiosignal)
    │   └─▶ msg „0.5 50 , 0 4000 50“  (inlet 0: Bang löst Ausgabe aus)
    │       └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │           └─▶ pow~ 4  (inlet 0: Signal)
    │               └─▶ *~  (inlet 1: Faktor)
    │                   └─▶ outlet~  (inlet 0: Audiosignal)  … bereits oben
    └─▶ float \$1  (inlet 0: setzen und ausgeben (heiß))
        └─▶ floatatom #8  (inlet 0: Wert)  … bereits oben

floatatom #15
└─▶ outlet  (inlet 0: Wert)
```

## Objekte

- `osc~`
- `outlet~`
- `*~`
- `t f b, f 7`
- `mtof`
- `float \$1`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `5 0 0 0 - - - 0` ×2
- `vline~`
- `pow~ 4`
- `0.5 50 \, 0 4000 50`
- `inlet`
- `outlet`
- `route float bang`
- `print instance number`

