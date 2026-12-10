# echo~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 46 |
| Verbindungen | 51 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Delay Time
Delay Level
delay feedback
audio in left
audio in right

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

inlet #2
├─▶ clip 0 2000 #28  (inlet 0: Wert)
│   └─▶ msg „\$1 100“ #11  (inlet 0: Bang löst Ausgabe aus)
│       └─▶ line~ #10  (inlet 0: Zielwert)
│           └─▶ vd~ \$0-bufferL 250  (inlet 0: Verzögerungszeit (Signal))
│               ├─▶ *~ -0.25 #8  (inlet 0: Signal)
│               │   └─▶ delwrite~ \$0-bufferL 2000  (inlet 0: Signal)
│               └─▶ *~ 0.1 #7  (inlet 0: Signal)
│                   └─▶ outlet~ #9  (inlet 0: Audiosignal)
└─▶ clip 0 2000 #38  (inlet 0: Wert)
    └─▶ msg „\$1 100“ #36  (inlet 0: Bang löst Ausgabe aus)
        └─▶ line~ #35  (inlet 0: Zielwert)
            └─▶ vd~ \$0-bufferR 250  (inlet 0: Verzögerungszeit (Signal))
                ├─▶ *~ -0.25 #33  (inlet 0: Signal)
                │   └─▶ delwrite~ \$0-bufferR 2000  (inlet 0: Signal)
                └─▶ *~ 0.1 #32  (inlet 0: Signal)
                    └─▶ outlet~ #34  (inlet 0: Audiosignal)

inlet #3
├─▶ clip 0 1 #22  (inlet 0: Wert)
│   └─▶ *~ 0.1 #7  (inlet 1: Faktor)
└─▶ clip 0 1 #37  (inlet 0: Wert)
    └─▶ *~ 0.1 #32  (inlet 1: Faktor)

inlet~ #5
├─▶ outlet~ #9  (inlet 0: Audiosignal)
└─▶ delwrite~ \$0-bufferL 2000  (inlet 0: Signal)

inlet #6
└─▶ clip 0 0.95  (inlet 0: Wert)
    └─▶ * -1  (inlet 0: Wert (heiß))
        ├─▶ *~ -0.25 #8  (inlet 1: Faktor)
        └─▶ *~ -0.25 #33  (inlet 1: Faktor)

loadbang
├─▶ t b b #18  (inlet 0: Wert)
│   ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   │   └─▶ sel 0 #19  (inlet 0: Wert)
│   │       └─▶ floatatom #20  (inlet 0: Wert)
│   │           ├─▶ clip 0 1 #22  (inlet 0: Wert)
│   │           └─▶ clip 0 1 #37  (inlet 0: Wert)
│   └─▶ msg „0.3“  (inlet 0: Bang löst Ausgabe aus)
│       └─▶ floatatom #20  (inlet 0: Wert)
├─▶ t b b #23  (inlet 0: Wert)
│   ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   │   └─▶ sel 0 #24  (inlet 0: Wert)
│   │       └─▶ floatatom #25  (inlet 0: Wert)
│   │           ├─▶ clip 0 2000 #28  (inlet 0: Wert)
│   │           └─▶ clip 0 2000 #38  (inlet 0: Wert)
│   └─▶ msg „250“  (inlet 0: Bang löst Ausgabe aus)
│       └─▶ floatatom #25  (inlet 0: Wert)
└─▶ t b b #13  (inlet 0: Wert)
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #14  (inlet 0: Wert)
    │       └─▶ floatatom #15  (inlet 0: Wert)
    │           └─▶ clip 0 0.95  (inlet 0: Wert)
    └─▶ msg „0.35“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom #15  (inlet 0: Wert)

inlet~ #31
├─▶ outlet~ #34  (inlet 0: Audiosignal)
└─▶ delwrite~ \$0-bufferR 2000  (inlet 0: Signal)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `delwrite~` — schreibt in eine Verzögerungsleitung · Inlets: 0: Signal · 1: Verzögerungszeit (Nachricht)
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
- `vd~` — liest aus einer Verzögerungsleitung mit variablem Abstand · Inlets: 0: Verzögerungszeit (Signal)

## Objekte

- `inlet` ×3
- `inlet~` ×2
- `*~ 0.1` ×2
- `*~ -0.25` ×2
- `outlet~` ×2
- `line~` ×2
- `\$1 100` ×2
- `* -1`
- `t b b` ×3
- `sel 0` ×3
- `5 0 0 0 - - - 0` ×3
- `f \$3`
- `loadbang`
- `f \$2`
- `clip 0 1` ×2
- `f \$1`
- `250`
- `clip 0 2000` ×2
- `clip 0 0.95`
- `delwrite~ \$0-bufferL 2000`
- `vd~ \$0-bufferL 250`
- `delwrite~ \$0-bufferR 2000`
- `vd~ \$0-bufferR 250`
- `0.3`
- `0.35`

