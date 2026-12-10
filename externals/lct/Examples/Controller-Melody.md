# Controller-Melody

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/Controller-Melody.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/Controller-Melody.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/Controller-Melody.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 15 |
| Verbindungen | 17 |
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

midi 8
└─▶ clip 21 93  (inlet 0: Wert)
    └─▶ hsl  (inlet 0: Wert)
        ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ floatatom  (inlet 0: Wert)
        │       └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
        │           └─▶ change  (inlet 0: Wert)
        │               └─▶ polysynth~, f 12  (inlet 0: Pitch (Inlet 1))
        │                   ├─▶ echo~ 250  (inlet 0: Signal)
        │                   └─▶ echo~ 250  (inlet 1: Verzögerung)
        └─▶ periodic 12 100 20  (inlet 0: Bereich)
            └─▶ polysynth~, f 12  (inlet 1: Velocity)

floatatom „Release“
└─▶ polysynth~, f 12  (inlet 4)

tgl „Start“
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ f  (inlet 0: setzen und ausgeben (heiß))

floatatom „Vol“ [0–1]
└─▶ out~ 0.1  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `change` — gibt nur bei geändertem Wert aus · Inlets: 0: Wert
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `echo~` — Stereo-Echo mit Rückkopplung · Inlets: 0: Signal · 1: Verzögerung · 2: Rückkopplung
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hsl` — Horizontaler Schieberegler (UI) · Inlets: 0: Wert
- `midi` — MIDI-Eingang des Toolkits (Pitch/Velocity) · Inlets: 0: je nach Konfiguration
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `periodic` — periodische Wellenform um eine Mitte · Inlets: 0: Bereich · 1: Mitte
- `polysynth~` — 4-stimmiger polyphoner Synth · Inlets: 0: Pitch (Inlet 1) · 1: Velocity · 2: Trigger
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `out~ 0.1`
- `5 0 0 0 - - - 0`
- `midi 8`
- `5 0 0 2 Release - - 0`
- `tempo 120 0.25`
- `tgl 15 0 empty empty Start 17 7 0 10 #fcfcfc #000000 #000000`
- `polysynth~, f 12`
- `f`
- `change`
- `periodic 12 100 20`
- `echo~ 250`
- `hsl 128 15 0 127 0 0 empty empty empty -2 -8 0 10 #fcfcfc`
- `5 0 1 2 Vol - - 0`
- `clip 21 93`
- `quant 0 2 4 7 9`

