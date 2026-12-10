# midi-random-chords

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-random-chords.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-random-chords.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/midi-random-chords.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 15 |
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

tgl
└─▶ tempo 114 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 80 12  (inlet 0: Pitch)
        ├─▶ rand 60 10  (inlet 0: Bang)
        │   ├─▶ rand 60 4  (inlet 0: Bang)
        │   │   └─▶ quant 0 2 3 5 7 8 10  (inlet 0: Pitch)
        │   │       ├─▶ midi, f 6  (inlet 0: je nach Konfiguration)
        │   │       └─▶ rand 100 20  (inlet 0: Bang)
        │   │           └─▶ midi, f 6  (inlet 1)
        │   ├─▶ rand 60 12  (inlet 0: Bang)
        │   │   └─▶ quant 0 2 3 5 7 8 10  (inlet 0: Pitch)
        │   └─▶ quant 0 2 3 5 7 8 10  (inlet 0: Pitch)
        ├─▶ * 80  (inlet 0: Wert (heiß))
        │   └─▶ midi, f 6  (inlet 2)
        └─▶ rand 80 30  (inlet 0: Bang)
            └─▶ * 80  (inlet 1: Faktor (kalt))
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `midi` — MIDI-Eingang des Toolkits (Pitch/Velocity) · Inlets: 0: je nach Konfiguration
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000 0 1`
- `cycle 60 80 12`
- `quant 0 2 3 5 7 8 10`
- `rand 60 10`
- `rand 60 4`
- `rand 60 12`
- `midi, f 6`
- `* 80`
- `rand 100 20`
- `rand 80 30`
- `tempo 114 0.25`

