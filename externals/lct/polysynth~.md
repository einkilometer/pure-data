# polysynth~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysynth~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 47 |
| Verbindungen | 60 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „clear“
└─▶ poly 8 1  (inlet 0: Note)
    ├─▶ floatatom #0  (inlet 0: Wert)
    │   └─▶ - 1  (inlet 0: Wert (heiß))
    │       └─▶ spigot 0  (inlet 0: Nachricht)
    │           └─▶ pack f f f 500 10 500  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │               ├─▶ listbox  (inlet 0: Liste)
    │               └─▶ clone synth-wrapper 8  (inlet 0: je nach Inhalt)
    │                   ├─▶ /~ 4 #13  (inlet 0: Signal)
    │                   │   └─▶ outlet~ #19  (inlet 0: Audiosignal)
    │                   └─▶ /~ 4 #20  (inlet 0: Signal)
    │                       └─▶ outlet~ #21  (inlet 0: Audiosignal)
    ├─▶ floatatom #1  (inlet 0: Wert)
    │   └─▶ stripnote  (inlet 0: Note)
    │       ├─▶ pack f f f 500 10 500  (inlet 1: Wert 2 (kalt))
    │       │   ├─▶ listbox  (inlet 0: Liste)  … bereits oben
    │       │   └─▶ clone synth-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben
    │       └─▶ pack f f f 500 10 500  (inlet 2: Wert 3 (kalt))
    │           ├─▶ listbox  (inlet 0: Liste)  … bereits oben
    │           └─▶ clone synth-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben
    └─▶ floatatom #2  (inlet 0: Wert)
        ├─▶ stripnote  (inlet 1: Velocity)
        │   ├─▶ pack f f f 500 10 500  (inlet 1: Wert 2 (kalt))  … bereits oben
        │   └─▶ pack f f f 500 10 500  (inlet 2: Wert 3 (kalt))  … bereits oben
        └─▶ spigot 0  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
            └─▶ pack f f f 500 10 500  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben

msg „stop“
└─▶ poly 8 1  (inlet 0: Note)
    ├─▶ floatatom #0  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
    └─▶ floatatom #2  (inlet 0: Wert)  … bereits oben

inlet pitch
├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
├─▶ unpack 0 0 0 0 0 0 0 0  (inlet 0: Liste)
│   ├─▶ clip 0 127  (inlet 0: Wert)
│   │   └─▶ sel 0 #42  (inlet 0: Wert)
│   │       └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
│   │           └─▶ poly 8 1  (inlet 0: Note)
│   │               ├─▶ floatatom #0  (inlet 0: Wert)  … bereits oben
│   │               ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
│   │               └─▶ floatatom #2  (inlet 0: Wert)  … bereits oben
│   ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
│   ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
│   ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
│   ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
│   ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
│   ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
│   └─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
└─▶ floatatom #46  (inlet 0: Wert)

inlet vel
└─▶ pack  (inlet 1: Wert 2 (kalt))
    └─▶ poly 8 1  (inlet 0: Note)  … bereits oben

inlet cutoff
└─▶ floatatom „Cutoff“ [0–10000]  (inlet 0: Wert)
    └─▶ pack f f f 500 10 500  (inlet 3)
        ├─▶ listbox  (inlet 0: Liste)  … bereits oben
        └─▶ clone synth-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

inlet attack
└─▶ floatatom „Attack“ [0–2000]  (inlet 0: Wert)
    └─▶ pack f f f 500 10 500  (inlet 4)
        ├─▶ listbox  (inlet 0: Liste)  … bereits oben
        └─▶ clone synth-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

inlet release
└─▶ floatatom „Release“ [0–2000]  (inlet 0: Wert)
    └─▶ pack f f f 500 10 500  (inlet 5)
        ├─▶ listbox  (inlet 0: Liste)  … bereits oben
        └─▶ clone synth-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

loadbang #25
└─▶ t b b #27  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #28  (inlet 0: Wert)
    │       └─▶ floatatom „Cutoff“ [0–10000]  (inlet 0: Wert)
    │           └─▶ pack f f f 500 10 500  (inlet 3)  … bereits oben
    └─▶ msg „2000“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom „Cutoff“ [0–10000]  (inlet 0: Wert)
            └─▶ pack f f f 500 10 500  (inlet 3)  … bereits oben

loadbang #29
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

**Beteiligte Klassen**

- `-` — Subtraktion · Inlets: 0: Wert (heiß) · 1: Subtrahend (kalt)
- `/~` — Division von Signalen · Inlets: 0: Signal · 1: Divisor
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `clone` — mehrere Instanzen eines Unterpatches · Inlets: 0: je nach Inhalt
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `listbox` — Listenfeld (Eingabe/Anzeige) · Inlets: 0: Liste
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `poly` — verteilt Noten auf Stimmen (MIDI-Polyfonie) · Inlets: 0: Note · 1: Velocity
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `spigot` — Tor: lässt Nachrichten durch oder blockiert · Inlets: 0: Nachricht · 1: 0 = blockiert, ungleich 0 = durch (kalt)
- `stripnote` — unterdrückt Note-Off (Velocity 0) · Inlets: 0: Note · 1: Velocity
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `unpack` — vereinzelt eine Liste auf mehrere Outlets · Inlets: 0: Liste

## Objekte

- `5 0 0 0 - - - 0` ×4
- `20 0 0 0 - - - 0`
- `clear`
- `pack`
- `stop`
- `- 1`
- `stripnote`
- `spigot 0`
- `5 0 10000 2 Cutoff - - 0`
- `5 0 2000 2 Attack - - 0`
- `5 0 2000 2 Release - - 0`
- `/~ 4` ×2
- `inlet pitch`
- `inlet vel`
- `inlet cutoff`
- `inlet attack`
- `inlet release`
- `outlet~` ×2
- `clone synth-wrapper 8`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `2000`
- `loadbang` ×4
- `f \$1`
- `t b b` ×3
- `sel 0` ×4
- `12`
- `350`
- `f \$2`
- `f \$3`
- `poly 8 1`
- `100`
- `unpack 0 0 0 0 0 0 0 0`
- `clip 0 127`
- `pack f f f 500 10 500`

