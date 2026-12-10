# fm~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/fm~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 86 |
| Verbindungen | 83 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

MIDI pitch
MIDI Velocity
Attack
Release
Env Mod
Mod index
C:M Ratio
Glide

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

inlet #4
└─▶ int  (inlet 0: setzen und ausgeben (heiß))
    └─▶ clip 0 127 #47  (inlet 0: Wert)
        └─▶ pack 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
            └─▶ msg „\$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
                └─▶ line 0 1  (inlet 0: Zielwert)
                    └─▶ t b f  (inlet 0: Wert)
                        ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
                        ├─▶ f 0.75  (inlet 0: setzen und ausgeben (heiß))
                        │   └─▶ pack 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
                        └─▶ mtof  (inlet 0: MIDI-Note)
                            ├─▶ floatatom „Freq“ [0–5000]  (inlet 0: Wert)
                            └─▶ *  (inlet 0: Wert (heiß))

inlet #6
└─▶ clip 0 127 #48  (inlet 0: Wert)
    └─▶ / 127  (inlet 0: Wert (heiß))
        ├─▶ expr if($f1 == 0 , 0.5 , $f1)  (inlet 0: variabler Eingang 1)
        │   └─▶ f 0.75  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ floatatom #39  (inlet 0: Wert)

inlet #9
└─▶ clip 0 500  (inlet 0: Wert)
    └─▶ floatatom [0–500]  (inlet 0: Wert)
        └─▶ *~ #56  (inlet 1: Faktor)
            └─▶ *~ #55  (inlet 1: Faktor)
                └─▶ +~ 1  (inlet 0: Signal)
                    └─▶ *~ 440  (inlet 0: Signal)
                        └─▶ osc~ 440 #51  (inlet 0: Frequenz)
                            ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)
                            └─▶ *~ #1  (inlet 0: Signal)

loadbang #10
└─▶ t b b #13  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #14  (inlet 0: Wert)
    │       └─▶ floatatom [0–500]  (inlet 0: Wert)
    └─▶ msg „5“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom [0–500]  (inlet 0: Wert)

inlet #17
└─▶ clip 0 2000  (inlet 0: Wert)
    └─▶ floatatom [1–200]  (inlet 0: Wert)
        └─▶ pack 0 0 0  (inlet 1: Wert 2 (kalt))
            └─▶ msg „\$1 \$2 , 0 \$3 \$2“  (inlet 0: Bang löst Ausgabe aus)
                └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
                    ├─▶ *~ #29  (inlet 1: Faktor)
                    │   ├─▶ *~ #1  (inlet 1: Faktor)
                    │   │   └─▶ outlet~  (inlet 0: Audiosignal)
                    │   └─▶ pow~ 0.25  (inlet 0: Signal)
                    │       └─▶ *~ #56  (inlet 0: Signal)
                    └─▶ *~ #29  (inlet 0: Signal)

loadbang #19
└─▶ t b b #21  (inlet 0: Wert)
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #22  (inlet 0: Wert)
    │       └─▶ floatatom [1–200]  (inlet 0: Wert)
    └─▶ msg „12“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom [1–200]  (inlet 0: Wert)

inlet #23
└─▶ clip 0 9000  (inlet 0: Wert)
    └─▶ floatatom [1–2000] #25  (inlet 0: Wert)
        └─▶ pack 0 0 0  (inlet 2: Wert 3 (kalt))

loadbang #24
└─▶ t b b #26  (inlet 0: Wert)
    ├─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #27  (inlet 0: Wert)
    │       └─▶ floatatom [1–2000] #25  (inlet 0: Wert)
    └─▶ msg „350“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom [1–2000] #25  (inlet 0: Wert)

tgl
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)

inlet #40
└─▶ clip 0 30  (inlet 0: Wert)
    └─▶ floatatom [0–200]  (inlet 0: Wert)
        └─▶ *  (inlet 1: Faktor (kalt))
            ├─▶ osc~ 440 #59  (inlet 0: Frequenz)
            │   └─▶ *~ #55  (inlet 0: Signal)
            └─▶ floatatom #60  (inlet 0: Wert)

loadbang #41
└─▶ t b b #43  (inlet 0: Wert)
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #44  (inlet 0: Wert)
    │       └─▶ floatatom [0–200]  (inlet 0: Wert)
    └─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom [0–200]  (inlet 0: Wert)

r \$0-gld
└─▶ pack 0 0  (inlet 1: Wert 2 (kalt))

inlet #76
└─▶ clip 0 10000  (inlet 0: Wert)
    └─▶ floatatom [1–2000] #78  (inlet 0: Wert)
        └─▶ s \$0-gld  (inlet 0: Nachricht)

loadbang #77
└─▶ t b b #79  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 120 Kanten)_

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `+~` — Addition von Signalen · Inlets: 0: Signal · 1: Summand
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `int` — speichert eine Ganzzahl (wie f, rundet) · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt)
- `line` — Rampe auf einen Zielwert im Steuerfluss · Inlets: 0: Zielwert · 1: Dauer in ms · 2: Startwert
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `mtof` — MIDI-Note → Frequenz in Hz · Inlets: 0: MIDI-Note
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `pow~` — Potenz auf Signale · Inlets: 0: Signal · 1: Exponent
- `r` — Empfänger eines globalen Namens · Inlets: —
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `tabwrite~` — schreibt ein Signal in eine Tabelle · Inlets: 0: Start-Bang · 1: Signal · 2: Array-Name
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1
- `vline~` — präzise Audio-Rampe mit Zeitplan · Inlets: 0: Zielwert, Dauer, Verzögerung als Liste

## Objekte

- `mtof`
- `*~` ×4
- `vline~`
- `/ 127`
- `inlet` ×7
- `outlet~`
- `loadbang` ×5
- `5 0 500 0 - - - 0`
- `f \$1`
- `t b b` ×5
- `sel 0` ×5
- `pack 0 0 0`
- `\$1 \$2 \, 0 \$3 \$2`
- `5 1 200 0 - - - 0`
- `5 1 2000 0 - - - 0` ×2
- `tabwrite~ \$0-display`
- `metro 100`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `12`
- `350`
- `t b f`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `expr if($f1 == 0 \, 0.5 \, $f1)`
- `5 0 0 0 - - - 0` ×2
- `5 0 200 0 - - - 0`
- `f \$2`
- `1`
- `clip 0 127` ×2
- `clip 0 2000`
- `clip 0 9000`
- `osc~ 440` ×2
- `+~ 1`
- `5 0 5000 2 Freq - - 0`
- `*~ 440`
- `*`
- `clip 0 500`
- `f \$3`
- `f \$4`
- `int`
- `f 0.75`
- `clip 0 30`
- `pow~ 0.25`
- `5`
- `line 0 1`
- `\$1 \$2`
- `r \$0-gld`
- `pack 0 0`
- `clip 0 10000`
- `s \$0-gld`
- `0`
- `f \$5`

