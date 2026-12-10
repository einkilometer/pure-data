# gate

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 11 |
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

inlet
├─▶ spigot 1  (inlet 0: Nachricht)
│   └─▶ outlet  (inlet 0: Wert)
└─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    └─▶ random 100  (inlet 0: Bang (heiß))
        └─▶ < 100  (inlet 0: Wert (heiß))
            └─▶ spigot 1  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))

inlet prob
└─▶ * 100  (inlet 0: Wert (heiß))
    └─▶ floatatom „Thresh“ [0–100]  (inlet 0: Wert)
        └─▶ < 100  (inlet 1: Vergleichswert (kalt))

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ * 100  (inlet 0: Wert (heiß))
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `<` — Vergleich kleiner → 0/1 · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `spigot` — Tor: lässt Nachrichten durch oder blockiert · Inlets: 0: Nachricht · 1: 0 = blockiert, ungleich 0 = durch (kalt)

## Objekte

- `inlet`
- `outlet`
- `spigot 1`
- `5 0 100 1 Thresh - -`
- `random 100`
- `inlet prob`
- `* 100`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 -262144 -1`
- `< 100`
- `f \$1`
- `loadbang`

