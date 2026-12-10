# panner~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/panner~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 23 |
| Verbindungen | 23 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

<-- Range: 0-.25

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

inlet~ signal
├─▶ *~ #2  (inlet 0: Signal)
│   └─▶ outlet~ left  (inlet 0: Audiosignal)
└─▶ *~ #3  (inlet 0: Signal)
    └─▶ outlet~ right  (inlet 0: Audiosignal)

inlet control
└─▶ / 4  (inlet 0: Wert (heiß))
    └─▶ floatatom [0–1]  (inlet 0: Wert)
        ├─▶ + 0.75  (inlet 0: Wert (heiß))
        │   └─▶ msg „\$1 10“ #11  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ line~ #10  (inlet 0: Zielwert)
        │           └─▶ cos~ #7  (inlet 0: Phasenindex)
        │               └─▶ *~ #3  (inlet 1: Faktor)
        └─▶ msg „\$1 10“ #13  (inlet 0: Bang löst Ausgabe aus)
            └─▶ line~ #12  (inlet 0: Zielwert)
                └─▶ cos~ #6  (inlet 0: Phasenindex)
                    └─▶ *~ #2  (inlet 1: Faktor)

loadbang
└─▶ t b b  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ clip 0 1  (inlet 0: Wert)
    │       └─▶ sel 0  (inlet 0: Wert)
    │           └─▶ floatatom  (inlet 0: Wert)
    │               └─▶ / 4  (inlet 0: Wert (heiß))
    └─▶ msg „0.5“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom  (inlet 0: Wert)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `cos~` — Cosinus-Wavetable-Oszillator · Inlets: 0: Phasenindex
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `inlet~` — Signal-Eingang eines Unterpatches · Inlets: —
- `line~` — Audio-Rampe auf einen Zielwert · Inlets: 0: Zielwert · 1: Dauer in ms
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `inlet~ signal`
- `inlet control`
- `*~` ×2
- `outlet~ left`
- `outlet~ right`
- `cos~` ×2
- `5 0 1 0 - - - 0`
- `+ 0.75`
- `line~` ×2
- `\$1 10` ×2
- `/ 4`
- `loadbang`
- `t b b`
- `0.5`
- `5 0 0 0 - - - 0`
- `clip 0 1`
- `sel 0`
- `f \$1`

