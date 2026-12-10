# gadsr

Pure Data documentation (doc) / 7.stuff/synth · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/gadsr.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/gadsr.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/synth/gadsr.pd.txt#L1>

_74 Objekte · 65 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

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

inlet #3
└─▶ floatatom #28  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 2)

inlet #5
└─▶ floatatom #33  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 3)

inlet #6
└─▶ floatatom #34  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 4)

inlet #7
└─▶ floatatom #35  (inlet 0: Wert)
    └─▶ Unterpatch  (inlet 5)

loadbang #19
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

