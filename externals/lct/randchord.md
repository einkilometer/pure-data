# randchord

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randchord.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 64 |
| Verbindungen | 96 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

> **Wie das zu lesen ist:** jede Zeile ist eine Verbindung im Patch —
> links das sendende Objekt, rechts das empfangende. `(inlet N: …)` nennt den
> Eingang, an dem die Verbindung landet, und was er bedeutet. Die Einrückung
> zeigt, was das angesprochene Objekt daraufhin weiterreicht; ein Objekt kann
> mehrere Ausgänge haben, deshalb entstehen Bäume.
>
> Pd setzt bei mehreren Eingängen zuerst den **rechten** und löst mit dem
> **linken** die Ausgabe aus („heiß“/„kalt“) — diese Reihenfolge ist Teil der
> Funktion eines Patches, nicht bloß eine Zeichenreihenfolge.

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet gen
└─▶ bng #17  (inlet 0: beliebige Nachricht → Bang)
    └─▶ t b b #24  (inlet 0: Wert)
        ├─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)
        │   └─▶ array get \$0-array  (inlet 0)
        │       └─▶ outlet list  (inlet 0: Wert)
        └─▶ f 4  (inlet 0: setzen und ausgeben (heiß))
            ├─▶ t f b  (inlet 0: Wert)
            │   ├─▶ until  (inlet 0: Anzahl)
            │   │   └─▶ t b b #2  (inlet 0: Wert)
            │   │       ├─▶ random 12  (inlet 0: Bang (heiß))
            │   │       │   └─▶ + 60  (inlet 0: Wert (heiß))
            │   │       └─▶ f  (inlet 0: setzen und ausgeben (heiß))
            │   │           ├─▶ + 1  (inlet 0: Wert (heiß))
            │   │           └─▶ array set \$0-array  (inlet 1)
            │   └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
            │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ array size \$0-array  (inlet 0)

loadbang #19
└─▶ t b b #23  (inlet 0: Wert)
    ├─▶ f 4  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #18  (inlet 0: Wert)
    │       └─▶ floatatom #20  (inlet 0: Wert)
    │           ├─▶ array size \$0-array  (inlet 0)
    │           └─▶ f 4  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #11  (inlet 0: Wert)
    │       └─▶ floatatom #12  (inlet 0: Wert)
    │           └─▶ + 60  (inlet 1: Summand (kalt))
    │               └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 0: Pitch)
    │                   └─▶ array set \$0-array  (inlet 0)
    └─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
        └─▶ sel 0 #9  (inlet 0: Wert)
            └─▶ floatatom #10  (inlet 0: Wert)
                └─▶ random 12  (inlet 1: Bereich N (kalt))

inlet send
└─▶ bng #31  (inlet 0: beliebige Nachricht → Bang)

inlet scale
└─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 1: Tonklassenliste)

inlet numbOfNotes
└─▶ floatatom #20  (inlet 0: Wert)

inlet pitchRange
└─▶ max 0  (inlet 0: Wert (heiß))
    └─▶ floatatom #10  (inlet 0: Wert)

loadbang #35
├─▶ f \$5  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 1: Wert 2 (kalt))
│   │   └─▶ t a b  (inlet 0: Wert)
│   │       ├─▶ spigot 0  (inlet 0: Nachricht)
│   │       │   └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)
│   │       │       └─▶ msg „0 4 7 0 0 0 0 0 0 0 0 0“  (inlet 0: Bang löst Ausgabe aus)
│   │       │           └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 1: Tonklassenliste)
│   │       └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
│   │           └─▶ spigot 0  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$6  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 2: Wert 3 (kalt))
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$7  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 3)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$8  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 4)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$9  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 5)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$10  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 6)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$11  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 7)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$12  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 8)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$13  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 9)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$14  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 10)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$15  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 11)
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
├─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
│   └─▶ Unterpatch #53  (inlet 0: je nach Inhalt)
└─▶ msg „0 4 7 0 0 0 0 0 0 0 0 0“  (inlet 0: Bang löst Ausgabe aus)

floatatom #52
└─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))

inlet cntralPitch
└─▶ floatatom #12  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `array` — Datenarray (Tabelle im Graph) · Inlets: —
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `max` — größerer der beiden Werte · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `spigot` — Tor: lässt Nachrichten durch oder blockiert · Inlets: 0: Nachricht · 1: 0 = blockiert, ungleich 0 = durch (kalt)
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `until` — wiederholt einen Bang N-mal · Inlets: 0: Anzahl · 1: Start-Bang

## Objekte

- `f` ×2
- `+ 1`
- `t b b` ×3
- `until`
- `t f b`
- `0` ×2
- `array size \$0-array`
- `max 0`
- `sel 0` ×3
- `5 0 0 0 - - - 0` ×4
- `array set \$0-array`
- `f \$1`
- `random 12`
- `inlet gen`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `loadbang` ×2
- `f \$2`
- `f \$3`
- `inlet send`
- `outlet list`
- `f 4`
- `+ 60`
- `quant 0 1 2 3 4 5 6 7 8 9 10 11`
- `inlet scale`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `array get \$0-array`
- `inlet numbOfNotes`
- `inlet pitchRange`
- `pack 0 0 0 0 0 0 0 0 0 0 0 0`
- `set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 \$10 \$11 \$12`
- `f \$4`
- `f \$5`
- `f \$6`
- `f \$7`
- `f \$8`
- `f \$9`
- `f \$10`
- `f \$11`
- `f \$12`
- `f \$13`
- `f \$14`
- `f \$15`
- `0 4 7 0 0 0 0 0 0 0 0 0`
- `t a b`
- `+`
- `t b f`
- `inlet`
- `route bang float`
- `outlet`
- `spigot 0`
- `inlet cntralPitch`

