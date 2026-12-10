# gain~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/gain~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 6 |
| Verbindungen | 6 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Sereo (or mono) gain control with mute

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

floatatom „Level“
└─▶ gain~ 0.1  (inlet 2)
    ├─▶ out~ 1  (inlet 0: Audiosignal)
    └─▶ out~ 1  (inlet 1: Volume)

tgl „Mute“
└─▶ gain~ 0.1  (inlet 3)

osc~ 200
├─▶ gain~ 0.1  (inlet 0: Signal)
└─▶ gain~ 0.1  (inlet 1: Verstärkung 0..1)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `gain~` — Stereo-/Mono-Lautstärkeregler (UI) · Inlets: 0: Signal · 1: Verstärkung 0..1
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `5 0 0 2 Level\ 0\ -\ 1 - - 0`
- `tgl 15 0 empty empty Mute 17 7 0 10 #fcfcfc #000000 #000000`
- `osc~ 200`
- `out~ 1`
- `gain~ 0.1`

