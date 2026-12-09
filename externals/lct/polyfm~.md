# polyfm~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polyfm~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polyfm~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polyfm~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 54 |
| Verbindungen | 68 |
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
    │           └─▶ pack f f f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │               ├─▶ listbox  (inlet 0: Liste)
    │               └─▶ clone fm-wrapper 8  (inlet 0: je nach Inhalt)
    │                   ├─▶ /~ 4 #14  (inlet 0: Signal)
    │                   │   └─▶ outlet~ #19  (inlet 0: Audiosignal)
    │                   └─▶ /~ 4 #20  (inlet 0: Signal)
    │                       └─▶ outlet~ #21  (inlet 0: Audiosignal)
    ├─▶ floatatom #1  (inlet 0: Wert)
    │   └─▶ stripnote  (inlet 0: Note)
    │       ├─▶ pack f f f f f f f  (inlet 1: Wert 2 (kalt))
    │       │   ├─▶ listbox  (inlet 0: Liste)  … bereits oben
    │       │   └─▶ clone fm-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben
    │       └─▶ pack f f f f f f f  (inlet 2: Wert 3 (kalt))
    │           ├─▶ listbox  (inlet 0: Liste)  … bereits oben
    │           └─▶ clone fm-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben
    └─▶ floatatom #2  (inlet 0: Wert)
        ├─▶ stripnote  (inlet 1: Velocity)
        │   ├─▶ pack f f f f f f f  (inlet 1: Wert 2 (kalt))  … bereits oben
        │   └─▶ pack f f f f f f f  (inlet 2: Wert 3 (kalt))  … bereits oben
        └─▶ spigot 0  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
            └─▶ pack f f f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben

msg „0“
└─▶ pack  (inlet 1: Wert 2 (kalt))
    └─▶ poly 8 1  (inlet 0: Note)
        ├─▶ floatatom #0  (inlet 0: Wert)  … bereits oben
        ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
        └─▶ floatatom #2  (inlet 0: Wert)  … bereits oben

msg „stop“
└─▶ poly 8 1  (inlet 0: Note)
    ├─▶ floatatom #0  (inlet 0: Wert)  … bereits oben
    ├─▶ floatatom #1  (inlet 0: Wert)  … bereits oben
    └─▶ floatatom #2  (inlet 0: Wert)  … bereits oben

inlet pitch
├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
└─▶ unpack 0 0 0 0 0 0 0 0  (inlet 0: Liste)
    ├─▶ clip 0 127  (inlet 0: Wert)
    │   └─▶ sel 0 #51  (inlet 0: Wert)
    │       └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │           └─▶ poly 8 1  (inlet 0: Note)  … bereits oben
    ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
    ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
    ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
    ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
    ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
    ├─▶ clip 0 127  (inlet 0: Wert)  … bereits oben
    └─▶ clip 0 127  (inlet 0: Wert)  … bereits oben

inlet vel
└─▶ pack  (inlet 1: Wert 2 (kalt))
    └─▶ poly 8 1  (inlet 0: Note)  … bereits oben

inlet attack
└─▶ floatatom „Attack“ [0–2000]  (inlet 0: Wert)
    └─▶ pack f f f f f f f  (inlet 5)
        ├─▶ listbox  (inlet 0: Liste)  … bereits oben
        └─▶ clone fm-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

inlet release
└─▶ floatatom „Release“ [0–2000]  (inlet 0: Wert)
    └─▶ pack f f f f f f f  (inlet 6)
        ├─▶ listbox  (inlet 0: Liste)  … bereits oben
        └─▶ clone fm-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben

loadbang #23
└─▶ t b b #25  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #26  (inlet 0: Wert)
    │       └─▶ floatatom „Mod“ [0–10000]  (inlet 0: Wert)
    │           └─▶ pack f f f f f f f  (inlet 3)
    │               ├─▶ listbox  (inlet 0: Liste)  … bereits oben
    │               └─▶ clone fm-wrapper 8  (inlet 0: je nach Inhalt)  … bereits oben
    └─▶ msg „20“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom „Mod“ [0–10000]  (inlet 0: Wert)
            └─▶ pack f f f f f f f  (inlet 3)  … bereits oben

loadbang #27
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

- `5 0 0 0 - - - 0` ×3
- `20 0 0 0 - - - 0`
- `clear`
- `pack`
- `0`
- `stop`
- `- 1`
- `stripnote`
- `spigot 0`
- `5 0 10000 2 Mod\ Index - - 0`
- `5 0 2000 2 Attack - - 0`
- `5 0 2000 2 Release - - 0`
- `/~ 4` ×2
- `inlet pitch`
- `inlet vel`
- `inlet attack`
- `inlet release`
- `outlet~` ×2
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `loadbang` ×5
- `f \$1`
- `t b b` ×4
- `sel 0` ×5
- `12`
- `350`
- `poly 8 1`
- `clone fm-wrapper 8`
- `inlet mod-index`
- `20`
- `5 0 10000 2 CM-Ratio - - 0`
- `f \$2`
- `f \$3`
- `f \$4`
- `inlet cm-ratio`
- `1`
- `pack f f f f f f f`
- `100`
- `unpack 0 0 0 0 0 0 0 0`
- `clip 0 127`

