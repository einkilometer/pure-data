# polysynth~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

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
    │       └─▶ pack f f f 500 10 500  (inlet 2: Wert 3 (kalt))
    └─▶ floatatom #2  (inlet 0: Wert)
        ├─▶ stripnote  (inlet 1: Velocity)
        └─▶ spigot 0  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))

msg „stop“
└─▶ poly 8 1  (inlet 0: Note)

inlet pitch
├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
├─▶ unpack 0 0 0 0 0 0 0 0  (inlet 0: Liste)
│   ├─▶ clip 0 127  (inlet 0: Wert)
│   │   └─▶ sel 0 #42  (inlet 0: Wert)
│   │       └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
│   │           └─▶ poly 8 1  (inlet 0: Note)
└─▶ floatatom #46  (inlet 0: Wert)

inlet vel
└─▶ pack  (inlet 1: Wert 2 (kalt))

inlet cutoff
└─▶ floatatom „Cutoff“ [0–10000]  (inlet 0: Wert)
    └─▶ pack f f f 500 10 500  (inlet 3)

inlet attack
└─▶ floatatom „Attack“ [0–2000]  (inlet 0: Wert)
    └─▶ pack f f f 500 10 500  (inlet 4)

inlet release
└─▶ floatatom „Release“ [0–2000]  (inlet 0: Wert)
    └─▶ pack f f f 500 10 500  (inlet 5)

loadbang #25
└─▶ t b b #27  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #28  (inlet 0: Wert)
    │       └─▶ floatatom „Cutoff“ [0–10000]  (inlet 0: Wert)
    └─▶ msg „2000“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom „Cutoff“ [0–10000]  (inlet 0: Wert)

loadbang #29
└─▶ t b b #30  (inlet 0: Wert)
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #31  (inlet 0: Wert)
    │       └─▶ floatatom „Attack“ [0–2000]  (inlet 0: Wert)
    └─▶ msg „12“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom „Attack“ [0–2000]  (inlet 0: Wert)

loadbang #33
└─▶ t b b #34  (inlet 0: Wert)
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #35  (inlet 0: Wert)
    │       └─▶ floatatom „Release“ [0–2000]  (inlet 0: Wert)
    └─▶ msg „350“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom „Release“ [0–2000]  (inlet 0: Wert)

loadbang #41
└─▶ msg „100“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ pack  (inlet 1: Wert 2 (kalt))
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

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

