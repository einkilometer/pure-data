# cycle-drums

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-drums.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-drums.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/cycle-drums.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 28 |
| Verbindungen | 26 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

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
        │   │   ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)  … bereits oben
        │   │   ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
        │   │   └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
        │   └─▶ drums~, f 10  (inlet 2)
        │       ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)  … bereits oben
        │       ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
        │       └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
        ├─▶ rand 90 30  (inlet 0: Bang)
        │   ├─▶ floatatom #11  (inlet 0: Wert)
        │   └─▶ drums~, f 10  (inlet 5)
        │       ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)  … bereits oben
        │       ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
        │       └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
        └─▶ rand 110 10  (inlet 0: Bang)
            └─▶ drums~, f 10  (inlet 4)
                ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)  … bereits oben
                ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
                └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

loadbang
└─▶ tgl #8  (inlet 0: 0/1)
    └─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
        └─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `drums~` — synthetisches Schlagzeug · Inlets: 0: Trigger · 1: Level
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `tabwrite~` — schreibt ein Signal in eine Tabelle · Inlets: 0: Start-Bang · 1: Signal · 2: Array-Name
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1` ×2
- `bng 15 50 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `4 4 2 2 1 1 1 1`
- `100 50 70 50`
- `sel 36 38 42`
- `tabwrite~ \$0-display`
- `metro 100`
- `36 42 38 42`
- `1`
- `5 0 0 0 - - - 0` ×2
- `rand 90 30`
- `0.5`
- `rand 110 10`
- `2`
- `2 2 1 1`
- `sel 0 1 2 3 4`
- `rand 2 2`
- `cycle 42 100 2`
- `5 0 1 2 Vol - - 0`
- `loadbang`
- `tempo 130 0.25`
- `drums~, f 10`
- `out~ 0.1`

