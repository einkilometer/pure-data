# modrand-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/modrand-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 12 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

When the input modulo is 0 then bang a random outlet
Argumnets: Mod value , Max rand value (1-4)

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
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    └─▶ floatatom „Input“  (inlet 0: Wert)
        └─▶ modrand 4 4  (inlet 0: Zählerwert)
            ├─▶ bng #1  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ bng #3  (inlet 0: beliebige Nachricht → Bang)
            └─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)

floatatom „Modulo“ [0–100]
└─▶ modrand 4 4  (inlet 1)

floatatom „Number“
└─▶ modrand 4 4  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `modrand` — gibt bei Modulo 0 einen Bang auf einen zufälligen Outlet · Inlets: 0: Zählerwert
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `5 0 0 1 Input\ number\ (>=\ 0) - - 0`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×3
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `tempo 120 1`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `5 0 100 1 Modulo\ value - - 0`
- `5 0 0 1 Number\ of\ outlets\ (1\ to\ 4) - - 0`
- `modrand 4 4`

