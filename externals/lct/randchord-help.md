# randchord-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 19 |
| Verbindungen | 18 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Generate a chord with random pitches
args - noteNumb centralPitch pitchDeviation pitchSet
Scale (pitchSet)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 141.6 0.25  (inlet 0: Start/Stopp)
    ├─▶ cycle, f 10  (inlet 0: Pitch)
    │   └─▶ bng „Send“  (inlet 0: beliebige Nachricht → Bang)
    │       └─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 5)
    │           └─▶ polysynth~  (inlet 0: Pitch (Inlet 1))
    │               ├─▶ out~ 0.5  (inlet 0: Audiosignal)
    │               └─▶ out~ 0.5  (inlet 1: Volume)
    └─▶ % 16  (inlet 0: Wert (heiß))
        └─▶ sel 0  (inlet 0: Wert)
            └─▶ bng „Gen“  (inlet 0: beliebige Nachricht → Bang)
                └─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 0: Bang)
                    └─▶ polysynth~  (inlet 0: Pitch (Inlet 1))  … bereits oben

loadbang
├─▶ msg „1 1 2 4 2 2 4“  (inlet 0: Bang löst Ausgabe aus)
│   └─▶ cycle, f 10  (inlet 3)
│       └─▶ bng „Send“  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
└─▶ msg „0 2 4 7 9“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 4)
        └─▶ polysynth~  (inlet 0: Pitch (Inlet 1))  … bereits oben

floatatom „Note“
└─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 1)
    └─▶ polysynth~  (inlet 0: Pitch (Inlet 1))  … bereits oben

floatatom „Central“ [12–110]
└─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 2)
    └─▶ polysynth~  (inlet 0: Pitch (Inlet 1))  … bereits oben

floatatom „Pitch“ [12–127]
└─▶ randchord 4 60 12 0 2 4 5 7 9  (inlet 3)
    └─▶ polysynth~  (inlet 0: Pitch (Inlet 1))  … bereits oben
```

**Beteiligte Klassen**

- `%` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `polysynth~` — 4-stimmiger polyphoner Synth · Inlets: 0: Pitch (Inlet 1) · 1: Velocity · 2: Trigger
- `randchord` — erzeugt einen Akkord mit zufälligen Pitches · Inlets: 0: Bang
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `bng 15 250 50 0 empty empty Gen 5 -10 0 12 #fcfcfc #000000`
- `bng 15 250 50 0 empty empty Send 8 -10 0 12 #fcfcfc`
- `0 2 4 7 9`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `cycle, f 10`
- `1 1 2 4 2 2 4`
- `tempo 141.6 0.25`
- `% 16`
- `sel 0`
- `polysynth~`
- `out~ 0.5`
- `loadbang`
- `5 0 0 2 Note\ Numb - - 0`
- `5 12 110 2 Central\ pitch - - 0`
- `5 12 127 2 Pitch\ range - - 0`
- `randchord 4 60 12 0 2 4 5 7 9`

