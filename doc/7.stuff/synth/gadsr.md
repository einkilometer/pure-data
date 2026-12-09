# gadsr

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/gadsr.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/gadsr.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/gadsr.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 74 |
| Verbindungen | 65 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

trigger
level
attack
decay
sustain
release
trigger
level
to line~
from
here
from
zero
attack time
decay time
sustain level
release time
DECAY
[gadsr] - arguments: level , attack time , decay time

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #0
└─▶ Unterpatch  (inlet 0: je nach Inhalt)
    └─▶ line~  (inlet 0: Zielwert)
        ├─▶ outlet~  (inlet 0: Audiosignal)
        └─▶ snapshot~  (inlet 0: Signal)
            └─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
                └─▶ floatatom #17  (inlet 0: Wert)
                    └─▶ t f b  (inlet 0: Wert)
                        ├─▶ pack f 20  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                        │   └─▶ line~  (inlet 0: Zielwert)
                        └─▶ msg „0“ #36  (inlet 0: Bang löst Ausgabe aus)
                            └─▶ Unterpatch  (inlet 0: je nach Inhalt)

inlet #1
└─▶ floatatom #38  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 1)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben

inlet #3
└─▶ floatatom #28  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 2)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben

inlet #5
└─▶ floatatom #33  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 3)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben

inlet #6
└─▶ floatatom #34  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 4)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben

inlet #7
└─▶ floatatom #35  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 5)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben

loadbang #19
└─▶ metro 200  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ snapshot~  (inlet 0: Signal)
        └─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben

loadbang #20
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #38  (inlet 0: Wert)
│       └─▶ Unterpatch  (inlet 1)  … bereits oben
├─▶ f \$2 #27  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #28  (inlet 0: Wert)
│       └─▶ Unterpatch  (inlet 2)  … bereits oben
├─▶ f \$2 #30  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #33  (inlet 0: Wert)
│       └─▶ Unterpatch  (inlet 3)  … bereits oben
├─▶ f \$2 #31  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #34  (inlet 0: Wert)
│       └─▶ Unterpatch  (inlet 4)  … bereits oben
└─▶ f \$2 #32  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #35  (inlet 0: Wert)
        └─▶ Unterpatch  (inlet 5)  … bereits oben

bng #21
└─▶ msg „-1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ Unterpatch  (inlet 0: je nach Inhalt)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben

bng #22
└─▶ msg „0“ #23  (inlet 0: Bang löst Ausgabe aus)
    └─▶ Unterpatch  (inlet 0: je nach Inhalt)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben

bng #24
└─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ Unterpatch  (inlet 0: je nach Inhalt)
        └─▶ line~  (inlet 0: Zielwert)  … bereits oben
```

## Objekte

- `inlet` ×12
- `line~`
- `outlet~`
- `snapshot~`
- `metro 200`
- `set \$1`
- `5 0 0 0 - - - 0`
- `f \$1`
- `loadbang` ×2
- `bng 15 250 50 0 empty empty empty 0 -6 0 8 #dfdfdf #000000` ×3
- `0` ×3
- `1`
- `-1`
- `f \$2` ×4
- `4 0 0 0 - - - 0` ×5
- `outlet`
- `moses`
- `t b b`
- `* 0.01`
- `del`
- `*`
- `pack`
- `sel 0`
- `stop`
- `b`
- `pack float float`
- `float` ×2
- `pack f f`
- `t f b`
- `pack f 20`

