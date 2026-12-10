# direct-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct-help.pd.txt#L1>

_36 Objekte · 33 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Node rules determine when and where
to pass the pulse on to next.
Select the outlet , either 0 , 1 , 2 , or 3
Direct inlet to one of up to four outlets (0-3)
Pass on values to a selected outlet
Similified Example

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ metro 0.25 120 permin  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ cycle, f 10  (inlet 0: Pitch)
        └─▶ direct #21  (inlet 0: Puls)
            ├─▶ bng #5  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ mod 4  (inlet 0: Wert (heiß))
            │   └─▶ sel 3  (inlet 0: Wert)
            │       └─▶ msg „1“ #10  (inlet 0: Bang löst Ausgabe aus)
            │           └─▶ s next  (inlet 0: Nachricht)
            ├─▶ bng #7  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ random 10  (inlet 0: Bang (heiß))
            │       └─▶ sel 0 2  (inlet 0: Wert)
            │           ├─▶ msg „0“ #8  (inlet 0: Bang löst Ausgabe aus)
            │           │   └─▶ s next  (inlet 0: Nachricht)
            │           └─▶ msg „2“  (inlet 0: Bang löst Ausgabe aus)
            │               └─▶ s next  (inlet 0: Nachricht)
            └─▶ bng #12  (inlet 0: beliebige Nachricht → Bang)
                └─▶ f  (inlet 0: setzen und ausgeben (heiß))
                    ├─▶ + 1  (inlet 0: Wert (heiß))
                    │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                    ├─▶ sel 7  (inlet 0: Wert)
                    │   ├─▶ msg „1“ #17  (inlet 0: Bang löst Ausgabe aus)
                    │   │   └─▶ s next  (inlet 0: Nachricht)
                    │   └─▶ msg „0“ #18  (inlet 0: Bang löst Ausgabe aus)
                    │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                    └─▶ floatatom #19  (inlet 0: Wert)

r next
└─▶ direct #21  (inlet 1)

floatatom #27
└─▶ direct #21  (inlet 1)

floatatom „Data“
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

