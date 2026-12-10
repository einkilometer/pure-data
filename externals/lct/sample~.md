# sample~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/sample~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 119 |
| Verbindungen | 126 |
| Verschachtelungstiefe | 2 |
| Canvas-Ebenen | 6 |

## Beschreibung

Bang at end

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
└─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ msg „read -resize \$1 \$2-sampleDataL \$2-sam“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ soundfiler  (inlet 0: Dateiname (read))
            ├─▶ floatatom „Samples“  (inlet 0: Wert)
            │   ├─▶ t b f #41  (inlet 0: Wert)
            │   │   ├─▶ floatatom „0-1“ [0–1] #22  (inlet 0: Wert)
            │   │   │   └─▶ * #21  (inlet 0: Wert (heiß))
            │   │   │       └─▶ floatatom #23  (inlet 0: Wert)
            │   │   └─▶ * #21  (inlet 1: Faktor (kalt))
            │   ├─▶ * #36  (inlet 1: Faktor (kalt))
            │   │   └─▶ floatatom #38  (inlet 0: Wert)
            │   │       └─▶ s \$0-scrub  (inlet 0: Nachricht)
            │   └─▶ floatatom „samples“ [0–1]  (inlet 0: Wert)
            │       └─▶ * 1  (inlet 0: Wert (heiß))
            │           └─▶ floatatom #27  (inlet 0: Wert)
            │               └─▶ s \$0-end  (inlet 0: Nachricht)
            ├─▶ / 44.1  (inlet 0: Wert (heiß))
            │   └─▶ floatatom „Millis“  (inlet 0: Wert)
            │       └─▶ floatatom #13  (inlet 0: Wert)
            │           └─▶ / 1  (inlet 0: Wert (heiß))
            │               ├─▶ pack 0 f f  (inlet 2: Wert 3 (kalt))
            │               └─▶ delay 0  (inlet 1: Verzögerung in ms (kalt))
            └─▶ unpack f f f  (inlet 0: Liste)
                ├─▶ floatatom „samplerate“  (inlet 0: Wert)
                │   └─▶ * 0.001  (inlet 0: Wert (heiß))
                │       ├─▶ / 44.1  (inlet 1: Divisor (kalt))
                │       └─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 2)
                │           └─▶ floatatom #13  (inlet 0: Wert)
                └─▶ floatatom #91  (inlet 0: Wert)
                    └─▶ expr if ($f1 == 1 , 1 , 0)  (inlet 0: variabler Eingang 1)
                        └─▶ *~ 0  (inlet 1: Faktor)
                            └─▶ outlet~ #83  (inlet 0: Audiosignal)

loadbang #9
└─▶ t b b  (inlet 0: Wert)
    ├─▶ Unterpatch #69  (inlet 0: je nach Inhalt)
    │   └─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ f \$0  (inlet 0: setzen und ausgeben (heiß))
        └─▶ pack s f  (inlet 1: Wert 2 (kalt))

inlet name
└─▶ pack s f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))

hsl
└─▶ t b f #34  (inlet 0: Wert)
    ├─▶ floatatom #13  (inlet 0: Wert)
    └─▶ floatatom [0.5–2]  (inlet 0: Wert)
        └─▶ / 1  (inlet 1: Divisor (kalt))

inlet start%
└─▶ clip 0 1 #79  (inlet 0: Wert)
    └─▶ floatatom „0-1“ [0–1] #22  (inlet 0: Wert)

r \$0-start
├─▶ f #14  (inlet 1: nur setzen, ohne Ausgabe (kalt))
│   └─▶ pack 0 f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
│       └─▶ msg „\$1 , \$2 \$3“  (inlet 0: Bang löst Ausgabe aus)
│           └─▶ vline~ #12  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
│               ├─▶ tabread4~ \$0-sampleDataL  (inlet 0: Index (Signal))
│               │   └─▶ *~ #55  (inlet 0: Signal)
│               │       └─▶ *~ 0.8 #50  (inlet 0: Signal)
│               │           ├─▶ outlet~ #45  (inlet 0: Audiosignal)
│               │           └─▶ *~ 0  (inlet 0: Signal)
│               └─▶ tabread4~ \$0-sampleDataR  (inlet 0: Index (Signal))
│                   └─▶ *~ #85  (inlet 0: Signal)
│                       └─▶ *~ 0.8 #84  (inlet 0: Signal)
│                           └─▶ outlet~ #83  (inlet 0: Audiosignal)
└─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 0: variabler Eingang 1)

inlet end%
└─▶ floatatom [0–1]  (inlet 0: Wert)
    └─▶ clip 0 1 #78  (inlet 0: Wert)
        └─▶ t b f #42  (inlet 0: Wert)
            ├─▶ floatatom „samples“ [0–1]  (inlet 0: Wert)
            └─▶ * 1  (inlet 1: Faktor (kalt))

r \$0-end #30
└─▶ t b f #77  (inlet 0: Wert)
    ├─▶ bng #43  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 0: variabler Eingang 1)
    └─▶ expr (max($f1 , $f2) - min($f1 , $f2)) / $f3  (inlet 1: variabler Eingang 2)

r \$0-end #31
└─▶ pack 0 f f  (inlet 1: Wert 2 (kalt))

inlet speed
└─▶ floatatom [0–10]  (inlet 0: Wert)
    └─▶ clip 0.1 127  (inlet 0: Wert)
        ├─▶ moses 12 #64  (inlet 0: Wert)
        │   ├─▶ t b f #34  (inlet 0: Wert)
        │   ├─▶ floatatom #66  (inlet 0: Wert)
        │   └─▶ Unterpatch #58  (inlet 0: je nach Inhalt)
        │       └─▶ t b f #34  (inlet 0: Wert)
        └─▶ f #67  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ floatatom #60  (inlet 0: Wert)
                └─▶ t b b f  (inlet 0: Wert)
                    ├─▶ delay 3  (inlet 0: Bang)
                    │   └─▶ f #14  (inlet 0: setzen und ausgeben (heiß))
                    ├─▶ delay 0  (inlet 0: Bang)
                    │   └─▶ bng #74  (inlet 0: beliebige Nachricht → Bang)
                    │       └─▶ outlet  (inlet 0: Wert)
                    ├─▶ msg „0 3 , 1 0 3“  (inlet 0: Bang löst Ausgabe aus)
                    │   └─▶ vline~ #54  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
```

_(Darstellung gekürzt — der Patch hat mehr als 120 Kanten)_

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `array` — Datenarray (Tabelle im Graph) · Inlets: —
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
- `pow` — Potenz · Inlets: 0: Basis (heiß) · 1: Exponent (kalt)
- `r` — Empfänger eines globalen Namens · Inlets: —
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `soundfiler` — lädt/speichert Audio-Dateien in ein Array · Inlets: 0: Dateiname (read) · 1: Array-Name · 2: max. Länge · 3: …
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `tabread4~` — interpolierendes Auslesen einer Tabelle · Inlets: 0: Index (Signal) · 1: Array-Name (Nachricht)
- `unpack` — vereinzelt eine Liste auf mehrere Outlets · Inlets: 0: Liste
- `vline~` — präzise Audio-Rampe mit Zeitplan · Inlets: 0: Zielwert, Dauer, Verzögerung als Liste

## Objekte

- `soundfiler`
- `8 0 0 2 \ Samples - - 0`
- `8 0 0 2 \ Millis - - 0`
- `5 0 0 2 samplerate - - 0`
- `/ 44.1`
- `f \$0`
- `array define \$0-sampleData`
- `pack s f`
- `samples/hello.wav`
- `loadbang` ×3
- `* 0.001`
- `inlet name`
- `vline~` ×2
- `8 0 0 0 - - - 0` ×4
- `f` ×2
- `stop`
- `\$1 100`
- `/ 1`
- `5 0.5 2 0 - - - 0`
- `hsl 50 15 0.1 2 0 0 empty empty Speed -2 -8 0 10 #fcfcc4`
- `inlet start%`
- `*` ×2
- `5 0 1 1 0-1 - - 0` ×2
- `s \$0-start`
- `r \$0-start`
- `5 0 1 1 samples - - 0`
- `inlet end%`
- `s \$0-end`
- `r \$0-end` ×2
- `inlet speed`
- `5 0 10 0 - - - 0`
- `t b f` ×4
- `inlet scrub`
- `s \$0-scrub`
- `r \$0-scrub`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `expr (max($f1 \, $f2) - min($f1 \, $f2)) / $f3`
- `outlet~` ×2
- `inlet velocity`
- `/ 127`
- `clip 0 127`
- `* 1`
- `*~ 0.8` ×2
- `pack 0 f f`
- `5 0 1 0 - - - 0`
- `\$1 \, \$2 \$3`
- `*~` ×2
- `0 3 \, 1 0 3`
- `delay 3`
- `inlet midi-pitch`
- `1 1.059 1.122 1.189 1.26 1.334 1.414 1.498 1.578 1.682`
- `array set \$0-pitch-ratios`
- `outlet playback-speed`
- `array get \$0-pitch-ratios`
- `5 0 0 0 - - - 0` ×6
- `5 0 127 0 - - - 0` ×2
- `/ 12`
- `int`
- `- 2`
- `expr (pow(2 \, $f1) / 8.0) * $f2`
- `% 12`
- `t f f`
- `t b b f`
- `60`
- `inlet pitch`
- `moses 12` ×2
- `clip 0.1 127`
- `symbol \$1`
- `outlet` ×2
- `list trim`
- `pack s`
- `inlet`
- `t b b`
- `pow 1.3`
- `sel 0`
- `delay 0`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `clip 0 1` ×3
- `read -resize \$1 \$2-sampleDataL \$2-sampleDataR`
- `tabread4~ \$0-sampleDataL`

_… 4 weitere Objekt-Typen (siehe .pd.txt)_

