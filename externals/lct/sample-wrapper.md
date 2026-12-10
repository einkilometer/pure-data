# sample-wrapper

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample-wrapper.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample-wrapper.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample-wrapper.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 96 |
| Verbindungen | 118 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 3 |

## Beschreibung

Voice Numb at end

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

hsl
└─▶ t b f #8  (inlet 0: Wert)
    ├─▶ floatatom #1  (inlet 0: Wert)
    │   ├─▶ / 1  (inlet 0: Wert (heiß))
    │   │   └─▶ pack 0 f f  (inlet 2: Wert 3 (kalt))
    │   │       └─▶ msg „\$1 , \$2 \$3“  (inlet 0: Bang löst Ausgabe aus)
    │   │           └─▶ vline~ #0  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │   │               ├─▶ tabread4~ #20  (inlet 0: Index (Signal))
    │   │               │   └─▶ *~ 0.8 #18  (inlet 0: Signal)
    │   │               └─▶ tabread4~ #61  (inlet 0: Index (Signal))
    │   │                   └─▶ *~ 0.8 #60  (inlet 0: Signal)
    │   └─▶ floatatom #77  (inlet 0: Wert)
    │       └─▶ delay 0  (inlet 1: Verzögerung in ms (kalt))
    │           └─▶ bng #71  (inlet 0: beliebige Nachricht → Bang)
    │               └─▶ f #75  (inlet 0: setzen und ausgeben (heiß))
    │                   └─▶ outlet  (inlet 0: Wert)
    └─▶ floatatom [0.5–2]  (inlet 0: Wert)
        └─▶ / 1  (inlet 1: Divisor (kalt))

loadbang #22
└─▶ msg „60“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ f #23  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ floatatom #15  (inlet 0: Wert)
            └─▶ t b b f  (inlet 0: Wert)
                ├─▶ delay 3  (inlet 0: Bang)
                │   └─▶ f #2  (inlet 0: setzen und ausgeben (heiß))
                │       └─▶ pack 0 f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                ├─▶ delay 0  (inlet 0: Bang)
                ├─▶ msg „0 3 , 1 0 3“  (inlet 0: Bang löst Ausgabe aus)
                │   └─▶ vline~ #26  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
                │       ├─▶ *~ #27  (inlet 1: Faktor)
                │       │   └─▶ *~ #49  (inlet 0: Signal)
                │       └─▶ *~ #62  (inlet 1: Faktor)
                │           └─▶ *~ #63  (inlet 0: Signal)
                └─▶ moses 12  (inlet 0: Wert)
                    ├─▶ t b f #8  (inlet 0: Wert)
                    └─▶ Unterpatch  (inlet 0: je nach Inhalt)
                        └─▶ t b f #8  (inlet 0: Wert)

inlet
└─▶ unpack f f f f f f f f f f  (inlet 0: Liste)
    ├─▶ floatatom „Pitch“ [0–127]  (inlet 0: Wert)
    │   └─▶ f #23  (inlet 0: setzen und ausgeben (heiß))
    ├─▶ bng #50  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ pack 0 1e+06  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │       ├─▶ msg „1 3 , 0 \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
    │       │   └─▶ vline~ #48  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │       │       ├─▶ *~ #49  (inlet 1: Faktor)
    │       │       │   ├─▶ *~ 0  (inlet 0: Signal)
    │       │       │   │   ├─▶ outlet~ #19  (inlet 0: Audiosignal)
    │       │       │   │   └─▶ outlet~ #47  (inlet 0: Audiosignal)
    │       │       │   └─▶ *~ 1  (inlet 0: Signal)
    │       │       │       └─▶ panner~  (inlet 0: Signal)
    │       │       └─▶ *~ #63  (inlet 1: Faktor)
    │       └─▶ unpack f f  (inlet 0: Liste)
    │           ├─▶ floatatom #54  (inlet 0: Wert)
    │           └─▶ floatatom #55  (inlet 0: Wert)
    ├─▶ floatatom „Vol“ [0–1]  (inlet 0: Wert)
    │   └─▶ / 127  (inlet 0: Wert (heiß))
    │       └─▶ pow 1.3  (inlet 0: Basis (heiß))
    │           ├─▶ sel 0  (inlet 0: Wert)
    │           │   └─▶ msg „stop“  (inlet 0: Bang löst Ausgabe aus)
    │           │       └─▶ vline~ #0  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │           ├─▶ *~ 0.8 #18  (inlet 1: Faktor)
    │           │   └─▶ *~ #27  (inlet 0: Signal)
    │           └─▶ *~ 0.8 #60  (inlet 1: Faktor)
    │               └─▶ *~ #62  (inlet 0: Signal)
    ├─▶ floatatom „sRate“  (inlet 0: Wert)
    │   └─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 2)
    │       └─▶ floatatom #1  (inlet 0: Wert)
    ├─▶ floatatom „arrayID“  (inlet 0: Wert)
    │   ├─▶ msg „set \$1-sampleDataL“  (inlet 0: Bang löst Ausgabe aus)
    │   │   └─▶ tabread4~ #20  (inlet 0: Index (Signal))
    │   └─▶ msg „set \$1-sampleDataR“  (inlet 0: Bang löst Ausgabe aus)
    │       └─▶ tabread4~ #61  (inlet 0: Index (Signal))
    ├─▶ floatatom „Speed“ [0–127]  (inlet 0: Wert)
    │   └─▶ clip 0.1 127  (inlet 0: Wert)
    │       └─▶ f #23  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ floatatom „start“  (inlet 0: Wert)
    │   └─▶ floatatom #24  (inlet 0: Wert)
    │       ├─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 0: variabler Eingang 1)
    │       └─▶ f #2  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ floatatom „End“  (inlet 0: Wert)
    │   └─▶ floatatom #25  (inlet 0: Wert)
    │       └─▶ t b f #43  (inlet 0: Wert)
    │           ├─▶ bng #9  (inlet 0: beliebige Nachricht → Bang)
    │           │   └─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 0: variabler Eingang 1)
    │           ├─▶ pack 0 f f  (inlet 1: Wert 2 (kalt))
    │           └─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 1: variabler Eingang 2)
    ├─▶ floatatom „pan“  (inlet 0: Wert)
    │   └─▶ panner~  (inlet 1: Position 0..1)
    │       ├─▶ outlet~ #19  (inlet 0: Audiosignal)
    │       └─▶ outlet~ #47  (inlet 0: Audiosignal)
    ├─▶ floatatom „chan“  (inlet 0: Wert)
    │   ├─▶ == 1  (inlet 0: Wert (heiß))
    │   │   └─▶ *~ 1  (inlet 1: Faktor)
    │   └─▶ == 2  (inlet 0: Wert (heiß))
    │       └─▶ *~ 0  (inlet 1: Faktor)
    └─▶ floatatom „voice“  (inlet 0: Wert)
        └─▶ f #75  (inlet 1: nur setzen, ohne Ausgabe (kalt))

floatatom „Scrub“ [0–1]
└─▶ msg „\$1 100“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ vline~ #0  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
```

_(Darstellung gekürzt — der Patch hat mehr als 120 Kanten)_

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `==` — Vergleich auf Gleichheit → 0/1 · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `delay` — sendet einen Bang nach X ms einmal · Inlets: 0: Bang · 1: Verzögerung in ms (kalt)
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hsl` — Horizontaler Schieberegler (UI) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `moses` — teilt Zahlenstrom an einer Schwelle · Inlets: 0: Wert · 1: Schwelle (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `panner~` — verteilt ein Signal auf links/rechts · Inlets: 0: Signal · 1: Position 0..1
- `pow` — Potenz · Inlets: 0: Basis (heiß) · 1: Exponent (kalt)
- `r` — Empfänger eines globalen Namens · Inlets: —
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `tabread4~` — interpolierendes Auslesen einer Tabelle · Inlets: 0: Index (Signal) · 1: Array-Name (Nachricht)
- `unpack` — vereinzelt eine Liste auf mehrere Outlets · Inlets: 0: Liste
- `vline~` — präzise Audio-Rampe mit Zeitplan · Inlets: 0: Zielwert, Dauer, Verzögerung als Liste

## Objekte

- `vline~` ×3
- `8 0 0 0 - - - 0`
- `f` ×3
- `stop`
- `\$1 100`
- `/ 1`
- `5 0.5 2 0 - - - 0`
- `hsl 50 15 0.1 2 0 0 empty empty Speed -2 -8 0 10 #fcfcc4`
- `t b f` ×2
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc` ×3
- `expr (max($f1 \, $f2) - min($f1 \, $f2)) / $f3`
- `pack 0 f f`
- `\$1 \, \$2 \$3`
- `delay 3`
- `t b b f`
- `5 0 0 0 - - - 0` ×10
- `moses 12`
- `sel 0`
- `*~ 0.8` ×2
- `outlet~` ×2
- `tabread4~` ×2
- `60`
- `loadbang` ×3
- `*~` ×4
- `0 3 \, 1 0 3`
- `clip 0.1 127`
- `inlet`
- `5 0 127 2 Pitch - - 0`
- `5 0 1 2 Vol - - 0`
- `5 0 0 2 sRate - - 0`
- `5 0 0 2 arrayID - - 0`
- `5 0 0 2 start - - 0`
- `5 0 127 2 Speed - - 0`
- `5 0 0 2 End - - 0`
- `5 0 1 2 Scrub - - 0`
- `/ 127`
- `pow 1.3`
- `44.1`
- `inlet midi-pitch`
- `outlet playback-speed`
- `1 1.059 1.122 1.189 1.26 1.334 1.414 1.498 1.578 1.682`
- `array set \$0-pitch-ratios`
- `array get \$0-pitch-ratios`
- `5 0 127 0 - - - 0`
- `/ 12`
- `int`
- `- 2`
- `expr (pow(2 \, $f1) / 8.0) * $f2`
- `% 12`
- `t f f`
- `5 0 0 2 pan - - 0`
- `panner~`
- `r lct-sample-release`
- `unpack f f`
- `pack 0 1e+06`
- `1 3 \, 0 \$1 \$2`
- `4`
- `5 0 0 2 chan - - 0`
- `set \$1-sampleDataL`
- `set \$1-sampleDataR`
- `*~ 0`
- `*~ 1`
- `== 1`
- `== 2`
- `delay 0`
- `outlet`
- `5 0 0 2 voice - - 0`
- `unpack f f f f f f f f f f`

