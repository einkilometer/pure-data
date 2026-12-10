# sample~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 17 |
| Verbindungen | 15 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Either 1 or 60 is normal speed
load and playback a mono or stereo sample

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

msg „samples/hello.wav“
└─▶ sample~ samples/hello.wav  (inlet 2)
    ├─▶ out~ 0.5  (inlet 0: Audiosignal)
    └─▶ out~ 0.5  (inlet 1: Volume)

bng
└─▶ sample~ samples/hello.wav  (inlet 0: Start)

msg „samples/C4EP.wav“
└─▶ sample~ samples/hello.wav  (inlet 2)

tgl
└─▶ tempo 130 0.5  (inlet 0: Start/Stopp)
    └─▶ rand 60 5 12 100  (inlet 0: Bang)
        └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
            └─▶ sample~ samples/hello.wav  (inlet 0: Start)

floatatom „Speed“ [0–127]
└─▶ sample~ samples/hello.wav  (inlet 3)

floatatom „Start“ [0–1]
└─▶ sample~ samples/hello.wav  (inlet 4)

floatatom „End“ [0–1]
└─▶ sample~ samples/hello.wav  (inlet 5)

hsl
└─▶ sample~ samples/hello.wav  (inlet 6)

floatatom „Vel“ [0–127]
└─▶ sample~ samples/hello.wav  (inlet 1: Geschwindigkeit)

msg „samples/Birds.wav“
└─▶ sample~ samples/hello.wav  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hsl` — Horizontaler Schieberegler (UI) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich
- `sample~` — lädt und spielt ein Mono-/Stereo-Sample (1 oder 60 = normale Geschwindigkeit) · Inlets: 0: Start · 1: Geschwindigkeit
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `samples/hello.wav`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #c6ffc7`
- `samples/C4EP.wav`
- `tgl 15 0 empty empty empty 17 7 0 10 #c6ffc7 #000000 #000000`
- `tempo 130 0.5`
- `quant 0 2 4 7 9`
- `rand 60 5 12 100`
- `5 0 127 2 Speed\ (0.1-11.9\ &\ 12\ -\ 127) - -`
- `5 0 1 2 Start\ Pos\ (0-1) - - 0`
- `5 0 1 2 End\ Pos\ (0-1) - - 0`
- `hsl 100 15 0 1 0 0 empty empty Scrub\\\ (0-1) -2 -8`
- `5 0 127 2 Vel\ (0-127) - - 0`
- `sample~ samples/hello.wav`
- `out~ 0.5`
- `samples/Birds.wav`

