# polyfm~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polyfm~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polyfm~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polyfm~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 18 |
| Verbindungen | 15 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Play 4 notes
Inlet 1 - pitch
Inlet 2 - velocity
An 8 voice version of fm~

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

msg „4“
└─▶ until  (inlet 0: Anzahl)
    └─▶ t b b  (inlet 0: Wert)
        ├─▶ random 36  (inlet 0: Bang (heiß))
        │   └─▶ + 36  (inlet 0: Wert (heiß))
        │       └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
        │           └─▶ polyfm~ 20 1 12 350  (inlet 0: Pitch (Inlet 1))
        │               ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │               └─▶ out~ 0.1  (inlet 1: Volume)
        └─▶ random 50  (inlet 0: Bang (heiß))
            └─▶ + 60  (inlet 0: Wert (heiß))
                └─▶ polyfm~ 20 1 12 350  (inlet 1: Velocity)

floatatom „Mod“ [0–10000]
└─▶ polyfm~ 20 1 12 350  (inlet 2: Trigger)

floatatom „CM“ [0–2000]
└─▶ polyfm~ 20 1 12 350  (inlet 3)

floatatom „Attack“ [0–2000]
└─▶ polyfm~ 20 1 12 350  (inlet 4)

floatatom „Release“ [0–2000]
└─▶ polyfm~ 20 1 12 350  (inlet 5)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `polyfm~` — 4-stimmiger polyphoner FM-Synth · Inlets: 0: Pitch (Inlet 1) · 1: Velocity · 2: Trigger
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `until` — wiederholt einen Bang N-mal · Inlets: 0: Anzahl · 1: Start-Bang

## Objekte

- `4`
- `until`
- `t b b`
- `random 36`
- `quant 0 2 4 7 9`
- `+ 36`
- `5 0 10000 2 Mod\ Index - - 0`
- `5 0 2000 2 CM\ Ratio - - 0`
- `5 0 2000 2 Attack - - 0`
- `random 50`
- `+ 60`
- `out~ 0.1`
- `5 0 2000 2 Release - - 0`
- `polyfm~ 20 1 12 350`

