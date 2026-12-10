# savestate-ex1

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex1.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex1.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/savestate-ex1.pd.txt#L1>

_28 Objekte · 23 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

This is a waveshaping pulse generator using a Gaussian table lookup , as described in Theory and Technique of electronic music , chapter 6 The controls are "F" to set fundamental frequency , and "BW" to set bandwidth , both in cycles per second., f 68
Left outlet returns the list or lists to the abstraction which can use them to restore its state when it is reloaded., f 40
right outlet gets bang when parent patch is saved. In response we send [savestate] one or more lists that will be stored as part of the parent patch, f 41
This is an abstraction used by the [savestate] help file., f 29
Here we build and send a single list of parameters we want to save. The next example shows how you can store more than a single list., f 32

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

r \$0-bw
└─▶ pack  (inlet 1: Wert 2 (kalt))
    └─▶ savestate  (inlet 0: Bang (speichern))
        ├─▶ unpack  (inlet 0: Liste)
        │   ├─▶ s \$0-set-freq  (inlet 0: Nachricht)
        │   └─▶ s \$0-set-bw  (inlet 0: Nachricht)
        └─▶ f  (inlet 0: setzen und ausgeben (heiß))
            └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))

r \$0-set-bw
└─▶ floatatom „bandwidth“ [0–10000]  (inlet 0: Wert)
    ├─▶ / 1  (inlet 0: Wert (heiß))
    │   └─▶ *~  (inlet 1: Faktor)
    │       └─▶ expr~ exp(-$v1*$v1)  (inlet 0: Signal 1)
    │           └─▶ outlet~  (inlet 0: Audiosignal)
    └─▶ s \$0-bw  (inlet 0: Nachricht)

r \$0-set-freq
└─▶ floatatom „frequency“ [0–10000]  (inlet 0: Wert)
    └─▶ s \$0-freq  (inlet 0: Nachricht)

r \$0-freq #24
└─▶ * 0.5  (inlet 0: Wert (heiß))
    ├─▶ osc~  (inlet 0: Frequenz)
    │   └─▶ *~  (inlet 0: Signal)
    └─▶ max 1  (inlet 0: Wert (heiß))
        └─▶ t b f  (inlet 0: Wert)
            ├─▶ / 1  (inlet 0: Wert (heiß))
            └─▶ / 1  (inlet 1: Divisor (kalt))

r \$0-freq #25
└─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
```

