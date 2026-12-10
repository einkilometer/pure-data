# tempo

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo.pd.txt#L1>

_28 Objekte · 30 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

bangs

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet toggle
└─▶ tgl #0  (inlet 0: 0/1)
    └─▶ t f f  (inlet 0: Wert)
        ├─▶ metro 1 120 permin  (inlet 0: Start/Stopp (ungleich 0 startet))
        │   ├─▶ outlet  (inlet 0: Wert)
        │   ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
        │   │   ├─▶ + 1  (inlet 0: Wert (heiß))
        │   │   │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   │   └─▶ floatatom #14  (inlet 0: Wert)
        │   │       └─▶ outlet counter  (inlet 0: Wert)
        │   └─▶ tgl #23  (inlet 0: 0/1)
        │       └─▶ sel 1  (inlet 0: Wert)
        │           ├─▶ bng #26  (inlet 0: beliebige Nachricht → Bang)
        │           │   └─▶ timer  (inlet 0: Bang (Start))
        │           │       └─▶ floatatom #25  (inlet 0: Wert)
        │           └─▶ bng #27  (inlet 0: beliebige Nachricht → Bang)
        │               └─▶ timer  (inlet 1: Bang (Stopp))
        └─▶ sel 0  (inlet 0: Wert)
            ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
            │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ bng #19  (inlet 0: beliebige Nachricht → Bang)
                └─▶ outlet reset  (inlet 0: Wert)

inlet bpm
└─▶ floatatom „BPM“ [0–300]  (inlet 0: Wert)
    └─▶ msg „tempo \$1 permin“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ metro 1 120 permin  (inlet 0: Start/Stopp (ungleich 0 startet))

loadbang
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom „BPM“ [0–300]  (inlet 0: Wert)
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ metro 1 120 permin  (inlet 1: Intervall in ms (kalt))

inlet beat_length
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

