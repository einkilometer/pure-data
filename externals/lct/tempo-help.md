# tempo-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/tempo-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 13 |
| Verbindungen | 8 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Beat Length
Outputs a steady stream of bangs
at the set beats per minute
each beat length division (multiple)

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

tgl „Go“
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ floatatom „Counter“  (inlet 0: Wert)
    ├─▶ floatatom „ms“  (inlet 0: Wert)
    └─▶ bng „Bang“  (inlet 0: beliebige Nachricht → Bang)

msg „0.25“
└─▶ tempo 120 1  (inlet 2: Taktart (kalt))

floatatom „BPM“
└─▶ tempo 120 1  (inlet 1: BPM (kalt))

msg „1“
└─▶ tempo 120 1  (inlet 2: Taktart (kalt))
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty Go 0 -9 0 12 #fcfcfc #000000 #000000`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `tempo 120 1`
- `0.25`
- `5 0 0 2 BPM - - 0`
- `1`
- `5 0 0 3 Counter - - 0`
- `bng 15 250 50 0 empty empty Bang\ on\ start 0 25 0 12`
- `5 0 0 3 ms - - 0`

