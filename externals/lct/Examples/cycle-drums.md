# cycle-drums

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-drums.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-drums.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-drums.pd.txt#L1>

_28 Objekte · 26 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

## Beschreibung

Click message boxes

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl #0
└─▶ tempo 130 0.25  (inlet 0: Start/Stopp)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ cycle 42 100 2  (inlet 0: Pitch)
        ├─▶ sel 36 38 42  (inlet 0: Wert)
        │   ├─▶ rand 2 2  (inlet 0: Bang)
        │   │   ├─▶ floatatom #17  (inlet 0: Wert)
        │   │   └─▶ sel 0 1 2 3 4  (inlet 0: Wert)
        │   │       ├─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
        │   │       ├─▶ msg „2 2 1 1“  (inlet 0: Bang löst Ausgabe aus)
        │   │       ├─▶ msg „2“  (inlet 0: Bang löst Ausgabe aus)
        │   │       ├─▶ msg „4 4 2 2 1 1 1 1“  (inlet 0: Bang löst Ausgabe aus)
        │   │       └─▶ msg „0.5“  (inlet 0: Bang löst Ausgabe aus)
        │   ├─▶ drums~, f 10  (inlet 0: Trigger)
        │   │   ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)
        │   │   ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │   │   └─▶ out~ 0.1  (inlet 1: Volume)
        │   ├─▶ drums~, f 10  (inlet 1: Level)
        │   └─▶ drums~, f 10  (inlet 2)
        ├─▶ rand 90 30  (inlet 0: Bang)
        │   ├─▶ floatatom #11  (inlet 0: Wert)
        │   └─▶ drums~, f 10  (inlet 5)
        └─▶ rand 110 10  (inlet 0: Bang)
            └─▶ drums~, f 10  (inlet 4)

loadbang
└─▶ tgl #8  (inlet 0: 0/1)
    └─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
        └─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)
```

