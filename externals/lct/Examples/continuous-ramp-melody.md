# continuous-ramp-melody

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/continuous-ramp-melody.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/continuous-ramp-melody.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/continuous-ramp-melody.pd.txt#L1>

_17 Objekte · 18 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ metro 0.25 108 permin  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ cycle, f 10  (inlet 0: Pitch)
        ├─▶ fm~ 5 2 20 700  (inlet 1: Trigger)
        │   ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │   └─▶ out~ 0.1  (inlet 1: Volume)
        └─▶ ramp 8 60 72  (inlet 0: Zielwert)
            └─▶ floatatom #0  (inlet 0: Wert)
                └─▶ quant 0 2 3 5 6 9 11  (inlet 0: Pitch)
                    └─▶ change  (inlet 0: Wert)
                        └─▶ fm~ 5 2 20 700  (inlet 0: Frequenz)

t b b b
├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
├─▶ rand 72 12  (inlet 0: Bang)
│   └─▶ floatatom #6  (inlet 0: Wert)
│       └─▶ f 72  (inlet 1: nur setzen, ohne Ausgabe (kalt))
└─▶ f 72  (inlet 0: setzen und ausgeben (heiß))

hsl
└─▶ out~ 0.1  (inlet 2)

loadbang
└─▶ msg „100 80“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ cycle, f 10  (inlet 2)
```

