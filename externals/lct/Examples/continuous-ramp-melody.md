# continuous-ramp-melody

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/continuous-ramp-melody.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/continuous-ramp-melody.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/continuous-ramp-melody.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 17 |
| Verbindungen | 18 |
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
└─▶ metro 0.25 108 permin  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ cycle, f 10  (inlet 0: Pitch)
        ├─▶ fm~ 5 2 20 700  (inlet 1: Trigger)
        │   ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │   └─▶ out~ 0.1  (inlet 1: Volume)
        └─▶ ramp 8 60 72  (inlet 0: Zielwert)
            └─▶ floatatom #0  (inlet 0: Wert)
                └─▶ quant 0 2 3 5 6 9 11  (inlet 0: Pitch)
                    └─▶ change  (inlet 0: Wert)
                        └─▶ fm~ 5 2 20 700  (inlet 0: Frequenz)

t b b b
├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
├─▶ rand 72 12  (inlet 0: Bang)
│   └─▶ floatatom #6  (inlet 0: Wert)
│       └─▶ f 72  (inlet 1: nur setzen, ohne Ausgabe (kalt))
└─▶ f 72  (inlet 0: setzen und ausgeben (heiß))

hsl
└─▶ out~ 0.1  (inlet 2)

loadbang
└─▶ msg „100 80“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ cycle, f 10  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `change` — gibt nur bei geändertem Wert aus · Inlets: 0: Wert
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `fm~` — 2-Operator-FM-Synth · Inlets: 0: Frequenz · 1: Trigger · 2: Modulationstiefe · 3: Modulationsindex
- `hsl` — Horizontaler Schieberegler (UI) · Inlets: 0: Wert
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `ramp` — Rampenregler: fährt in einer Dauer auf einen neuen Wert · Inlets: 0: Zielwert · 1: Dauer in ms
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `6 0 0 0 - - - 0`
- `tgl 15 0 empty empty empty 17 7 0 10 #c4fcc4 #000000 #000000 0 1`
- `cycle, f 10`
- `metro 0.25 108 permin`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fce0c4 #000000 #000000`
- `rand 72 12`
- `5 0 0 0 - - - 0`
- `ramp 8 60 72`
- `t b b b`
- `f 72`
- `change`
- `hsl 128 15 0 1 0 0 empty empty Volume -2 -8 0 10 #fce0c4 #000000 #000000 0 1`
- `100 80`
- `quant 0 2 3 5 6 9 11`
- `loadbang`
- `fm~ 5 2 20 700`
- `out~ 0.1`

