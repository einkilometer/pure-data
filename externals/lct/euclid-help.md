# euclid-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/euclid-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 21 |
| Verbindungen | 14 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Euclidean Rhythm Generator
Reset
Bang out
Step out
Send reset to align
all euclid and cycle objects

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
└─▶ tempo 94 0.25  (inlet 0: Start/Stopp)
    ├─▶ bng #2  (inlet 0: beliebige Nachricht → Bang)
    └─▶ euclid 16 9 0  (inlet 0: Schritte)
        ├─▶ msg „1 10 , 0 200 10“  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │       └─▶ *~  (inlet 1: Faktor)
        │           ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │           └─▶ out~ 0.1  (inlet 1: Volume)
        └─▶ floatatom  (inlet 0: Wert)

osc~ 220
└─▶ *~  (inlet 0: Signal)

floatatom „Hits“ [0–100]
└─▶ euclid 16 9 0  (inlet 2: Reset)

floatatom „Seq“
└─▶ euclid 16 9 0  (inlet 1: Treffer)

floatatom „Rotation“ [0–16]
└─▶ euclid 16 9 0  (inlet 3)

bng #18
└─▶ s lct-cycle-reset  (inlet 0: Nachricht)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `euclid` — Euclidean-Rhythmus-Generator · Inlets: 0: Schritte · 1: Treffer · 2: Reset
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1
- `vline~` — präzise Audio-Rampe mit Zeitplan · Inlets: 0: Zielwert, Dauer, Verzögerung als Liste

## Objekte

- `tempo 94 0.25`
- `tgl 15 0 empty empty empty 17 7 0 10 #c6ffc7 #000000 #000000`
- `bng 15 50 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `osc~ 220`
- `*~`
- `vline~`
- `1 10 \, 0 200 10`
- `out~ 0.1`
- `5 0 100 2 Hits - - 0`
- `euclid 16 9 0`
- `5 0 0 2 Seq\ length - - 0`
- `5 0 16 2 Rotation - - 0`
- `5 0 0 0 - - - 0`
- `s lct-cycle-reset`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`

