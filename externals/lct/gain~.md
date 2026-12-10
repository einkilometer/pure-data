# gain~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 21 |
| Verbindungen | 22 |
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

inlet~ #0
└─▶ *~ 1 #5  (inlet 0: Signal)
    └─▶ clip~ -1 1 #19  (inlet 0: Signal)
        └─▶ outlet~ #2  (inlet 0: Audiosignal)

inlet~ #1
└─▶ *~ 1 #6  (inlet 0: Signal)
    └─▶ clip~ -1 1 #20  (inlet 0: Signal)
        └─▶ outlet~ #3  (inlet 0: Audiosignal)

inlet level
└─▶ clip 0 1000  (inlet 0: Wert)
    └─▶ expr if($f1 < 1 , pow($f1 , 2) , $f1)  (inlet 0: variabler Eingang 1)
        ├─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ msg „\$1 20“  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ line 0 1  (inlet 0: Zielwert)
        │           └─▶ floatatom  (inlet 0: Wert)
        │               ├─▶ *~ 1 #6  (inlet 1: Faktor)
        │               └─▶ *~ 1 #5  (inlet 1: Faktor)
        └─▶ floatatom  (inlet 0: Wert)

inlet mute
└─▶ sel 1  (inlet 0: Wert)
    ├─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ msg „\$1 20“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        └─▶ f  (inlet 0: setzen und ausgeben (heiß))

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 0 1000  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `clip~` — begrenzt ein Signal auf [min, max] · Inlets: 0: Signal · 1: untere Grenze · 2: obere Grenze
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `inlet~` — Signal-Eingang eines Unterpatches · Inlets: —
- `line` — Rampe auf einen Zielwert im Steuerfluss · Inlets: 0: Zielwert · 1: Dauer in ms · 2: Startwert
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert

## Objekte

- `inlet~` ×2
- `outlet~` ×2
- `inlet level`
- `*~ 1` ×2
- `f`
- `inlet mute`
- `5 0 0 0 - - - 0`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `sel 1`
- `0`
- `\$1 20`
- `line 0 1`
- `f \$1`
- `loadbang`
- `expr if($f1 < 1 \, pow($f1 \, 2) \, $f1)`
- `clip 0 1000`
- `clip~ -1 1` ×2

