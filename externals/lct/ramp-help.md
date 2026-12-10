# ramp-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp-help.pd.txt#L1>

_18 Objekte · 19 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Ramp smmothly transitions to a new value
Arguments: duration in milliseconds
Inlets: next value , transition duration

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ metro 1000  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ rand 0.5 0.4  (inlet 0: Bang)
        │   └─▶ ramp 1000 #13  (inlet 0: Zielwert)
        │       └─▶ panner~  (inlet 1: Position 0..1)
        │           ├─▶ echo~, f 10  (inlet 0: Signal)
        │           │   ├─▶ out~ 0.5  (inlet 0: Audiosignal)
        │           │   └─▶ out~ 0.5  (inlet 1: Volume)
        │           └─▶ echo~, f 10  (inlet 1: Verzögerung)
        ├─▶ rand 0.5 0.5  (inlet 0: Bang)
        │   └─▶ ramp 1000 #14  (inlet 0: Zielwert)
        │       └─▶ fm~ 0.1 0.0001 100 1000 1000  (inlet 3: Modulationsindex)
        │           └─▶ panner~  (inlet 0: Signal)
        ├─▶ rand 3 3  (inlet 0: Bang)
        │   └─▶ ramp 1000 #15  (inlet 0: Zielwert)
        │       └─▶ fm~ 0.1 0.0001 100 1000 1000  (inlet 4)
        └─▶ rand 70 20  (inlet 0: Bang)
            └─▶ ramp 1000 #12  (inlet 0: Zielwert)
                └─▶ fm~ 0.1 0.0001 100 1000 1000  (inlet 0: Frequenz)
```

