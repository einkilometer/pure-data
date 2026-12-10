# cycle

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle.pd.txt#L1>

_92 Objekte · 84 Verbindungen · Tiefe 1 · 4 Canvas-Ebene(n)_

## Beschreibung

pitch
velocity
pitch list
velocity list
duration list
beat cnt
duration
restart
pulse cnt
bang

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #5
└─▶ t l l #14  (inlet 0: Wert)
    ├─▶ array set \$0-pitches  (inlet 0)
    └─▶ list length #12  (inlet 0: beliebige Nachricht)
        └─▶ floatatom #13  (inlet 0: Wert)
            ├─▶ array size \$0-pitches  (inlet 0)
            └─▶ mod 4 #10  (inlet 1: Teiler (kalt))
                └─▶ floatatom #50  (inlet 0: Wert)
                    └─▶ array get \$0-pitches \$1 1  (inlet 0)
                        └─▶ floatatom #11  (inlet 0: Wert)
                            └─▶ outlet #0  (inlet 0: Wert)

inlet #6
└─▶ t l l #18  (inlet 0: Wert)
    ├─▶ array set \$0-velocities  (inlet 0)
    └─▶ list length #16  (inlet 0: beliebige Nachricht)
        └─▶ floatatom #17  (inlet 0: Wert)
            ├─▶ array size \$0-velocities  (inlet 0)
            └─▶ mod 4 #41  (inlet 1: Teiler (kalt))
                └─▶ floatatom #20  (inlet 0: Wert)
                    └─▶ array get \$0-velocities \$1 1  (inlet 0)
                        └─▶ floatatom #21  (inlet 0: Wert)
                            └─▶ outlet #1  (inlet 0: Wert)

inlet #23
└─▶ msg „0“ #61  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s \$0-reset #24  (inlet 0: Nachricht)

loadbang
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #27  (inlet 0: Wert)
│       └─▶ t l l #14  (inlet 0: Wert)
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom #28  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

