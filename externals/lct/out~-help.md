# out~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 13 |
| Verbindungen | 11 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Left
Right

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

osc~ 220
└─▶ *~  (inlet 0: Signal)
    └─▶ panner~ 0.5  (inlet 0: Signal)
        ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        └─▶ out~ 0.1  (inlet 1: Volume)

floatatom „Pan_position_(0.0_-_1.0)“ [0–1]
└─▶ panner~ 0.5  (inlet 1: Position 0..1)

floatatom „Volume_(0.0_-_1.0)“ [0–1]
└─▶ out~ 0.1  (inlet 2)

floatatom „Reverb_Level“ [0–100]
└─▶ out~ 0.1  (inlet 3)

tgl
└─▶ metro 500  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ msg „1 10 , 0 200 10“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
            └─▶ *~  (inlet 1: Faktor)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `panner~` — verteilt ein Signal auf links/rechts · Inlets: 0: Signal · 1: Position 0..1
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1
- `vline~` — präzise Audio-Rampe mit Zeitplan · Inlets: 0: Zielwert, Dauer, Verzögerung als Liste

## Objekte

- `osc~ 220`
- `5 0 1 2 Pan_position_(0.0_-_1.0) - - 0`
- `5 0 1 2 Volume_(0.0_-_1.0) - - 0`
- `5 0 100 2 Reverb_Level\ (0-100) - - 0`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `*~`
- `vline~`
- `metro 500`
- `1 10 \, 0 200 10`
- `out~ 0.1`
- `panner~ 0.5`

