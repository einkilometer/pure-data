# tempo

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 28 |
| Verbindungen | 30 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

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
        │                   └─▶ floatatom #25  (inlet 0: Wert)  … bereits oben
        └─▶ sel 0  (inlet 0: Wert)
            ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
            │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            │       ├─▶ + 1  (inlet 0: Wert (heiß))  … bereits oben
            │       └─▶ floatatom #14  (inlet 0: Wert)  … bereits oben
            └─▶ bng #19  (inlet 0: beliebige Nachricht → Bang)
                └─▶ outlet reset  (inlet 0: Wert)

inlet bpm
└─▶ floatatom „BPM“ [0–300]  (inlet 0: Wert)
    └─▶ msg „tempo \$1 permin“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ metro 1 120 permin  (inlet 0: Start/Stopp (ungleich 0 startet))
            ├─▶ outlet  (inlet 0: Wert)  … bereits oben
            ├─▶ f  (inlet 0: setzen und ausgeben (heiß))  … bereits oben
            └─▶ tgl #23  (inlet 0: 0/1)  … bereits oben

loadbang
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ floatatom „BPM“ [0–300]  (inlet 0: Wert)
│       └─▶ msg „tempo \$1 permin“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
└─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    └─▶ metro 1 120 permin  (inlet 1: Intervall in ms (kalt))
        ├─▶ outlet  (inlet 0: Wert)  … bereits oben
        ├─▶ f  (inlet 0: setzen und ausgeben (heiß))  … bereits oben
        └─▶ tgl #23  (inlet 0: 0/1)  … bereits oben

inlet beat_length
└─▶ metro 1 120 permin  (inlet 1: Intervall in ms (kalt))
    ├─▶ outlet  (inlet 0: Wert)  … bereits oben
    ├─▶ f  (inlet 0: setzen und ausgeben (heiß))  … bereits oben
    └─▶ tgl #23  (inlet 0: 0/1)  … bereits oben
```

**Beteiligte Klassen**

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1
- `timer` — misst die logische Zeit zwischen zwei Bangs · Inlets: 0: Bang (Start) · 1: Bang (Stopp)

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `tempo \$1 permin`
- `5 0 300 1 BPM - - 0`
- `inlet toggle`
- `inlet bpm`
- `loadbang`
- `outlet`
- `f \$1`
- `f \$2`
- `metro 1 120 permin`
- `inlet beat_length`
- `f`
- `+ 1`
- `5 0 0 0 - - - 0` ×2
- `sel 0`
- `0`
- `outlet counter`
- `outlet reset`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `t f f`
- `outlet ms`
- `timer`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `sel 1`
- `bng 15 50 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×2

