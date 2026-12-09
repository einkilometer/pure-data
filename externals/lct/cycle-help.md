# cycle-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/cycle-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 25 |
| Verbindungen | 13 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Pitch
Vel
Dur
Beat count
Pulse count
Velocity
Pitches
Dur
Send reset to align
all cycle objects

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl „Start“
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 100 4, f 16  (inlet 0: Pitch)
        ├─▶ floatatom #1  (inlet 0: Wert)
        ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ floatatom #6  (inlet 0: Wert)
        ├─▶ floatatom #4  (inlet 0: Wert)
        ├─▶ floatatom #13  (inlet 0: Wert)
        └─▶ floatatom #15  (inlet 0: Wert)

bng „Reset“
└─▶ cycle 60 100 4, f 16  (inlet 4)
    ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ floatatom #6  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #4  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #13  (inlet 0: Wert)  … bereits oben
    └─▶ floatatom #15  (inlet 0: Wert)  … bereits oben

msg „60 64“
└─▶ cycle 60 100 4, f 16  (inlet 1: Velocity)
    ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ floatatom #6  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #4  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #13  (inlet 0: Wert)  … bereits oben
    └─▶ floatatom #15  (inlet 0: Wert)  … bereits oben

msg „100 80 40“
└─▶ cycle 60 100 4, f 16  (inlet 2)
    ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ floatatom #6  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #4  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #13  (inlet 0: Wert)  … bereits oben
    └─▶ floatatom #15  (inlet 0: Wert)  … bereits oben

msg „8 2“
└─▶ cycle 60 100 4, f 16  (inlet 3)
    ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
    ├─▶ floatatom #6  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #4  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #13  (inlet 0: Wert)  … bereits oben
    └─▶ floatatom #15  (inlet 0: Wert)  … bereits oben

bng #22
└─▶ s lct-cycle-reset  (inlet 0: Nachricht)
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty Start 17 7 0 12 #fcfcfc #000000 #000000`
- `5 0 0 0 - - - 0` ×5
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `cycle 60 100 4, f 16`
- `bng 15 250 50 0 empty empty Reset 17 7 0 12 #fcfcfc`
- `60 64`
- `100 80 40`
- `8 2`
- `tempo 120 0.25`
- `s lct-cycle-reset`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`

