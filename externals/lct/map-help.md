# map-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 8 |
| Verbindungen | 6 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Map input that ranges from param 1 to param 2 to an output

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
└─▶ tempo 84 0.25  (inlet 0: Start/Stopp)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)

ctlin 80
└─▶ floatatom „MIDI“  (inlet 0: Wert)
    └─▶ map 0 127 60 250  (inlet 0: Wert)
        └─▶ floatatom „Mapped“  (inlet 0: Wert)
            └─▶ tempo 84 0.25  (inlet 1: BPM (kalt))
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `ctlin` — empfängt MIDI-Controller · Inlets: —
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `map` — bildet einen Eingangsbereich auf einen Ausgangsbereich ab · Inlets: 0: Wert · 1: Eingang min · 2: Eingang max · 3: Ausgang min · 4: Ausgang max
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `tempo 84 0.25`
- `ctlin 80`
- `5 0 0 1 MIDI\ value - - 0`
- `5 0 0 1 Mapped\ value - - 0`
- `map 0 127 60 250`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`

