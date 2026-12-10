# ramp-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 18 |
| Verbindungen | 19 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Ramp smmothly transitions to a new value
Arguments: duration in milliseconds
Inlets: next value , transition duration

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
└─▶ metro 1000  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ rand 0.5 0.4  (inlet 0: Bang)
        │   └─▶ ramp 1000 #13  (inlet 0: Zielwert)
        │       └─▶ panner~  (inlet 1: Position 0..1)
        │           ├─▶ echo~, f 10  (inlet 0: Signal)
        │           │   ├─▶ out~ 0.5  (inlet 0: Audiosignal)
        │           │   └─▶ out~ 0.5  (inlet 1: Volume)
        │           └─▶ echo~, f 10  (inlet 1: Verzögerung)
        ├─▶ rand 0.5 0.5  (inlet 0: Bang)
        │   └─▶ ramp 1000 #14  (inlet 0: Zielwert)
        │       └─▶ fm~ 0.1 0.0001 100 1000 1000  (inlet 3: Modulationsindex)
        │           └─▶ panner~  (inlet 0: Signal)
        ├─▶ rand 3 3  (inlet 0: Bang)
        │   └─▶ ramp 1000 #15  (inlet 0: Zielwert)
        │       └─▶ fm~ 0.1 0.0001 100 1000 1000  (inlet 4)
        └─▶ rand 70 20  (inlet 0: Bang)
            └─▶ ramp 1000 #12  (inlet 0: Zielwert)
                └─▶ fm~ 0.1 0.0001 100 1000 1000  (inlet 0: Frequenz)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `echo~` — Stereo-Echo mit Rückkopplung · Inlets: 0: Signal · 1: Verzögerung · 2: Rückkopplung
- `fm~` — 2-Operator-FM-Synth · Inlets: 0: Frequenz · 1: Trigger · 2: Modulationstiefe · 3: Modulationsindex
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `panner~` — verteilt ein Signal auf links/rechts · Inlets: 0: Signal · 1: Position 0..1
- `ramp` — Rampenregler: fährt in einer Dauer auf einen neuen Wert · Inlets: 0: Zielwert · 1: Dauer in ms
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `rand 0.5 0.4`
- `panner~`
- `out~ 0.5`
- `echo~, f 10`
- `rand 0.5 0.5`
- `rand 3 3`
- `metro 1000`
- `ramp 1000` ×4
- `rand 70 20`
- `fm~ 0.1 0.0001 100 1000 1000`

