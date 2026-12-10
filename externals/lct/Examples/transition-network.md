# transition-network

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/transition-network.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/transition-network.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/transition-network.pd.txt#L1>

_35 Objekte · 38 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Uses 'direct' to create a transition network

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle, f 10  (inlet 0: Pitch)
        └─▶ direct  (inlet 0: Puls)
            ├─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ s k  (inlet 0: Nachricht)
            ├─▶ mod 4  (inlet 0: Wert (heiß))
            │   └─▶ sel 3  (inlet 0: Wert)
            │       └─▶ msg „1“ #9  (inlet 0: Bang löst Ausgabe aus)
            │           └─▶ s next  (inlet 0: Nachricht)
            ├─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)
            │   ├─▶ random 10  (inlet 0: Bang (heiß))
            │   │   └─▶ sel 0 2  (inlet 0: Wert)
            │   │       ├─▶ msg „0“ #7  (inlet 0: Bang löst Ausgabe aus)
            │   │       │   └─▶ s next  (inlet 0: Nachricht)
            │   │       └─▶ msg „2“  (inlet 0: Bang löst Ausgabe aus)
            │   │           └─▶ s next  (inlet 0: Nachricht)
            │   └─▶ s s  (inlet 0: Nachricht)
            └─▶ bng #11  (inlet 0: beliebige Nachricht → Bang)
                ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
                │   ├─▶ + 1  (inlet 0: Wert (heiß))
                │   │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                │   ├─▶ sel 7  (inlet 0: Wert)
                │   │   ├─▶ msg „1“ #17  (inlet 0: Bang löst Ausgabe aus)
                │   │   │   └─▶ s next  (inlet 0: Nachricht)
                │   │   └─▶ msg „0“ #18  (inlet 0: Bang löst Ausgabe aus)
                │   │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                │   └─▶ floatatom  (inlet 0: Wert)
                └─▶ s h  (inlet 0: Nachricht)

r next
└─▶ direct  (inlet 1)

r k
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

