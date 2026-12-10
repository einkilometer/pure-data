# out~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/out~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 48 |
| Verbindungen | 51 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Volume
Left
Right
Rev level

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

inlet~ #1
└─▶ *~ #13  (inlet 0: Signal)
    ├─▶ *~ #26  (inlet 0: Signal)
    │   └─▶ dac~  (inlet 0: linkes Signal)
    └─▶ lop~ 7000 #40  (inlet 0: Signal)
        └─▶ rev3~ 90 75 3000 30  (inlet 0: Signal)
            ├─▶ hip~ 300 #15  (inlet 0: Signal)
            │   └─▶ dac~  (inlet 0: linkes Signal)
            └─▶ hip~ 300 #14  (inlet 0: Signal)
                └─▶ dac~  (inlet 1: rechtes Signal)

inlet #2
└─▶ * 0.95  (inlet 0: Wert (heiß))
    └─▶ clip 0 1  (inlet 0: Wert)
        └─▶ pow 2  (inlet 0: Basis (heiß))
            ├─▶ floatatom #34  (inlet 0: Wert)
            └─▶ pack 0 10  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                └─▶ line~  (inlet 0: Zielwert)
                    ├─▶ *~ #12  (inlet 1: Faktor)
                    │   ├─▶ *~ #27  (inlet 0: Signal)
                    │   │   └─▶ dac~  (inlet 1: rechtes Signal)
                    │   └─▶ lop~ 7000 #41  (inlet 0: Signal)
                    │       └─▶ rev3~ 90 75 3000 30  (inlet 1: Raumgröße)
                    └─▶ *~ #13  (inlet 1: Faktor)

inlet #4
└─▶ floatatom [0–100]  (inlet 0: Wert)
    └─▶ clip 0 100  (inlet 0: Wert)
        └─▶ / 100  (inlet 0: Wert (heiß))
            └─▶ pow 0.2  (inlet 0: Basis (heiß))
                ├─▶ * 100  (inlet 0: Wert (heiß))
                │   ├─▶ rev3~ 90 75 3000 30  (inlet 2: Dämpfung)
                │   └─▶ floatatom #25  (inlet 0: Wert)
                └─▶ expr 1 - $f1 / 3  (inlet 0: variabler Eingang 1)
                    └─▶ pow 0.6  (inlet 0: Basis (heiß))
                        ├─▶ *~ #27  (inlet 1: Faktor)
                        └─▶ *~ #26  (inlet 1: Faktor)

inlet~ #8
└─▶ *~ #12  (inlet 0: Signal)

loadbang #16
└─▶ t b b #17  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #18  (inlet 0: Wert)
    │       └─▶ floatatom #19  (inlet 0: Wert)
    │           └─▶ * 0.95  (inlet 0: Wert (heiß))
    └─▶ msg „0.5“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom #19  (inlet 0: Wert)

r lct-volume
└─▶ * 0.95  (inlet 0: Wert (heiß))

r lct-reverb
└─▶ clip 0 100  (inlet 0: Wert)

floatatom #35
├─▶ pow 2  (inlet 1: Exponent (kalt))
└─▶ floatatom #36  (inlet 0: Wert)

loadbang #42
└─▶ t b b #43  (inlet 0: Wert)
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #44  (inlet 0: Wert)
    │       └─▶ floatatom #45  (inlet 0: Wert)
    │           └─▶ floatatom [0–100]  (inlet 0: Wert)
    └─▶ msg „80“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom #45  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `dac~` — Audioausgabe an die Soundkarte · Inlets: 0: linkes Signal · 1: rechtes Signal
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hip~` — Hochpass · Inlets: 0: Signal · 1: Grenzfrequenz
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `inlet~` — Signal-Eingang eines Unterpatches · Inlets: —
- `line~` — Audio-Rampe auf einen Zielwert · Inlets: 0: Zielwert · 1: Dauer in ms
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `lop~` — Tiefpass · Inlets: 0: Signal · 1: Grenzfrequenz
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `pow` — Potenz · Inlets: 0: Basis (heiß) · 1: Exponent (kalt)
- `r` — Empfänger eines globalen Namens · Inlets: —
- `rev3~` — Hall (Reverb) · Inlets: 0: Signal · 1: Raumgröße · 2: Dämpfung
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `dac~`
- `inlet~` ×2
- `inlet` ×2
- `5 0 100 0 - - - 0`
- `clip 0 100`
- `line~`
- `*~` ×4
- `hip~ 300` ×2
- `loadbang` ×2
- `t b b` ×2
- `sel 0` ×2
- `5 0 0 0 - - - 0` ×6
- `f \$1`
- `0.5`
- `rev3~ 90 75 3000 30`
- `/ 100`
- `* 100`
- `pow 0.2`
- `expr 1 - $f1 / 3`
- `pow 0.6`
- `r lct-volume`
- `r lct-reverb`
- `pow 2`
- `pack 0 10`
- `clip 0 1`
- `* 0.95`
- `lop~ 7000` ×2
- `f \$2`
- `80`

