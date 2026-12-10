# periodic-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/periodic-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 20 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

range
centre
steps
Stepped simple harmonic motion
Count or bang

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
└─▶ tempo 140 0.5  (inlet 0: Start/Stopp)
    └─▶ floatatom [0–15]  (inlet 0: Wert)
        ├─▶ periodic 16 60 24  (inlet 0: Bereich)
        │   ├─▶ floatatom #1  (inlet 0: Wert)
        │   │   └─▶ periodic 8 1 0.2  (inlet 2)
        │   │       └─▶ floatatom #4  (inlet 0: Wert)
        │   │           └─▶ array set array1  (inlet 0)
        │   └─▶ floatatom „Glide“  (inlet 0: Wert)
        ├─▶ mod 16  (inlet 0: Wert (heiß))
        │   └─▶ array set array1  (inlet 1)
        └─▶ periodic 8 1 0.2  (inlet 0: Bereich)

msg „84“
└─▶ periodic 16 60 24  (inlet 2)

msg „12“
└─▶ periodic 16 60 24  (inlet 3)

msg „8“
└─▶ periodic 16 60 24  (inlet 1: Mitte)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `array` — Datenarray (Tabelle im Graph) · Inlets: —
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `mod` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `periodic` — periodische Wellenform um eine Mitte · Inlets: 0: Bereich · 1: Mitte
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `5 0 15 0 - - - 0`
- `5 0 0 0 - - - 0` ×2
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `periodic 16 60 24`
- `array set array1`
- `mod 16`
- `periodic 8 1 0.2`
- `84`
- `12`
- `8`
- `tempo 140 0.5`
- `5 0 0 1 Glide - - 0`

