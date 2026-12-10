# randseq-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/randseq-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 21 |
| Verbindungen | 20 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Generate a random sequence of numbers
Outputs a list
Ranging from the base up to bass plus the rand max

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

tgl „Start“
├─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
│   └─▶ cycle 1 90  (inlet 0: Pitch)
│       ├─▶ quant 0 3 5 7 9  (inlet 0: Pitch)
│       │   └─▶ floatatom #3  (inlet 0: Wert)
│       │       └─▶ synth~, f 11  (inlet 0: Frequenz)
│       │           ├─▶ out~ 0.5  (inlet 0: Audiosignal)
│       │           └─▶ out~ 0.5  (inlet 1: Volume)
│       └─▶ floatatom #18  (inlet 0: Wert)
│           └─▶ synth~, f 11  (inlet 1: Trigger)
└─▶ sel 1  (inlet 0: Wert)
    └─▶ bng „Gen“  (inlet 0: beliebige Nachricht → Bang)
        └─▶ randseq 8 36 12  (inlet 0: Bang)
            └─▶ cycle 1 90  (inlet 1: Velocity)

bng „Resend“
└─▶ randseq 8 36 12  (inlet 5)

floatatom „Steps“ [0–100]
└─▶ randseq 8 36 12  (inlet 1)

floatatom „Rand“ [0–100000]
└─▶ randseq 8 36 12  (inlet 3)

floatatom „Base“
└─▶ randseq 8 36 12  (inlet 2)

floatatom „Expand“
└─▶ randseq 8 36 12  (inlet 4)

bng
└─▶ randseq 8 60 60  (inlet 0: Bang)
    └─▶ cycle 1 90  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `randseq` — erzeugt eine Zufallsfolge von Zahlen · Inlets: 0: Bang
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `synth~` — monophoner subtraktiver Synth (Cutoff, Attack, Release, Glide) · Inlets: 0: Frequenz · 1: Trigger · 2: Velocity
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tempo 120 0.25`
- `tgl 15 0 empty empty Start 17 7 0 12 #fcfcfc #000000 #000000`
- `quant 0 3 5 7 9`
- `5 0 0 0 - - - 0` ×2
- `bng 15 250 50 0 empty empty Gen 17 7 0 10 #fcfcfc #000000`
- `bng 15 250 50 0 empty empty Resend 17 7 0 10 #fcfcfc`
- `5 0 100 2 Steps - - 0`
- `5 0 100000 2 Rand\ Max - - 0`
- `5 0 0 2 Base - - 0`
- `5 0 0 2 Expand\ (+-1.0) - - 0`
- `out~ 0.5`
- `synth~, f 11`
- `sel 1`
- `randseq 8 36 12`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `randseq 8 60 60`
- `cycle 1 90`

