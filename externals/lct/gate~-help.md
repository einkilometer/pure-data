# gate~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gate~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 15 |
| Verbindungen | 11 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Probabilistically let audio through or not
0 = never , 1 = always
0.5 = half the time
Arg 1 is likelihood value
Audio
Trig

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

tgl „Repeat_on-off“
└─▶ gate 0  (inlet 1: Wahrscheinlichkeit 0..1)
    └─▶ bng „Start“  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ gate~ 0.5  (inlet 1: Wahrscheinlichkeit)
        │   ├─▶ out~ 0.2  (inlet 0: Audiosignal)
        │   └─▶ out~ 0.2  (inlet 1: Volume)
        └─▶ sample~ samples/hello.wav  (inlet 0: Start)
            ├─▶ gate~ 0.5  (inlet 0: Signal)
            └─▶ gate 0  (inlet 0: Bang)

hsl
└─▶ out~ 0.2  (inlet 2)

floatatom „Probability_(0-1)“ [0–1]
└─▶ gate~ 0.5  (inlet 2)

tgl „Toggle“
└─▶ gate~ 0.5  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `gate` — lässt Bangs zufällig mit Wahrscheinlichkeit p durch · Inlets: 0: Bang · 1: Wahrscheinlichkeit 0..1
- `gate~` — lässt Audio zufällig mit Wahrscheinlichkeit p durch · Inlets: 0: Signal · 1: Wahrscheinlichkeit
- `hsl` — Horizontaler Schieberegler (UI) · Inlets: 0: Wert
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `sample~` — lädt und spielt ein Mono-/Stereo-Sample (1 oder 60 = normale Geschwindigkeit) · Inlets: 0: Start · 1: Geschwindigkeit
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `bng 15 250 50 0 empty empty Start 17 7 0 10 #c4fcc4 #000000`
- `tgl 15 0 empty empty Repeat_on-off 17 7 0 10 #fcfcfc #000000`
- `out~ 0.2`
- `hsl 50 15 0 1 0 0 empty empty Vol -2 -8 0 10 #fcfcfc`
- `gate~ 0.5`
- `5 0 1 2 Probability_(0-1) - - 0`
- `sample~ samples/hello.wav`
- `tgl 15 0 empty empty Toggle 0 -10 0 12 #c4fcc4 #000000`
- `gate 0`

