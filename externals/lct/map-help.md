# map-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pd.txt#L1>

_8 Objekte · 6 Verbindungen · Tiefe 0 · 1 Canvas-Ebene(n)_

## Beschreibung

Map input that ranges from param 1 to param 2 to an output

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 84 0.25  (inlet 0: Start/Stopp)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)

ctlin 80
└─▶ floatatom „MIDI“  (inlet 0: Wert)
    └─▶ map 0 127 60 250  (inlet 0: Wert)
        └─▶ floatatom „Mapped“  (inlet 0: Wert)
            └─▶ tempo 84 0.25  (inlet 1: BPM (kalt))
```

