# synth~

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/synth~.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 109 |
| Verbindungen | 112 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

MIDI pitch
MIDI Velocity
cutoff
Attack
Release
Env Mod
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
└─▶ clip 0 127 #45  (inlet 0: Wert)
    └─▶ t b f b b  (inlet 0: Wert)
        ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        ├─▶ f 0.75  (inlet 0: setzen und ausgeben (heiß))
        │   └─▶ pack 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │       └─▶ msg „\$1 \$2 , 0 \$3 \$2“  (inlet 0: Bang löst Ausgabe aus)
        │           └─▶ vline~  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │               ├─▶ *~ #55  (inlet 0: Signal)
        │               │   ├─▶ *~ #49  (inlet 0: Signal)
        │               │   ├─▶ *~ #1  (inlet 1: Faktor)
        │               │   └─▶ snapshot~  (inlet 0: Signal)
        │               └─▶ *~ #55  (inlet 1: Faktor)
        ├─▶ mtof  (inlet 0: MIDI-Note)
        │   ├─▶ pack 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │   │   └─▶ msg „\$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
        │   │       └─▶ line~  (inlet 0: Zielwert)
        │   │           └─▶ *~ #56  (inlet 1: Faktor)
        │   │               ├─▶ phasor~ #8  (inlet 0: Frequenz)
        │   │               └─▶ *~ 1.0005  (inlet 0: Signal)
        │   └─▶ hip~ 5  (inlet 1: Grenzfrequenz)
        │       ├─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)
        │       └─▶ *~ #1  (inlet 0: Signal)
        │           └─▶ outlet~  (inlet 0: Audiosignal)
        ├─▶ / 256  (inlet 0: Wert (heiß))
        │   └─▶ + 1  (inlet 0: Wert (heiß))
        │       └─▶ *~ #49  (inlet 1: Faktor)
        │           └─▶ *~ #46  (inlet 0: Signal)
        │               └─▶ +~ 50  (inlet 0: Signal)
        │                   ├─▶ vcf~ 0.4 #53  (inlet 1: Frequenz)
        │                   └─▶ vcf~ 0.4 #52  (inlet 1: Frequenz)
        ├─▶ Unterpatch #87  (inlet 0: je nach Inhalt)
        │   └─▶ *~ #56  (inlet 0: Signal)
        └─▶ Unterpatch #87  (inlet 1)

inlet #6
└─▶ clip 0 127 #80  (inlet 0: Wert)
    └─▶ / 127  (inlet 0: Wert (heiß))
        ├─▶ expr if($f1 == 0 , 0.5 , $f1)  (inlet 0: variabler Eingang 1)
        │   └─▶ f 0.75  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        └─▶ floatatom #41  (inlet 0: Wert)

inlet #10
└─▶ clip 0 20000  (inlet 0: Wert)
    └─▶ floatatom #14  (inlet 0: Wert)
        └─▶ *~ #46  (inlet 1: Faktor)

loadbang #13
└─▶ t b b #16  (inlet 0: Wert)
    ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #17  (inlet 0: Wert)
    │       └─▶ floatatom #14  (inlet 0: Wert)
    └─▶ msg „1500“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom #14  (inlet 0: Wert)

inlet #19
└─▶ clip 0 2000  (inlet 0: Wert)
    └─▶ floatatom [1–200]  (inlet 0: Wert)
        └─▶ pack 0 0 0  (inlet 1: Wert 2 (kalt))

loadbang #21
└─▶ t b b #23  (inlet 0: Wert)
    ├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #24  (inlet 0: Wert)
    │       └─▶ floatatom [1–200]  (inlet 0: Wert)
    └─▶ msg „12“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom [1–200]  (inlet 0: Wert)

inlet #26
└─▶ clip 0 9000  (inlet 0: Wert)
    └─▶ floatatom [1–2000] #28  (inlet 0: Wert)
        └─▶ pack 0 0 0  (inlet 2: Wert 3 (kalt))

loadbang #27
└─▶ t b b #29  (inlet 0: Wert)
    ├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #30  (inlet 0: Wert)
    │       └─▶ floatatom [1–2000] #28  (inlet 0: Wert)
    └─▶ msg „350“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ floatatom [1–2000] #28  (inlet 0: Wert)

tgl #35
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ tabwrite~ \$0-display  (inlet 0: Start-Bang)

loadbang #62
└─▶ random 20  (inlet 0: Bang (heiß))
    └─▶ / 10  (inlet 0: Wert (heiß))
        └─▶ + 3  (inlet 0: Wert (heiß))
            └─▶ s \$0-vib-rate  (inlet 0: Nachricht)

r \$0-gld
└─▶ pack 0 0  (inlet 1: Wert 2 (kalt))

inlet #68
└─▶ clip 0 10000  (inlet 0: Wert)
    └─▶ floatatom [1–2000] #70  (inlet 0: Wert)
        └─▶ s \$0-gld  (inlet 0: Nachricht)

loadbang #69
└─▶ t b b #71  (inlet 0: Wert)
    ├─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ sel 0 #72  (inlet 0: Wert)
    │       └─▶ floatatom [1–2000] #70  (inlet 0: Wert)
```

_(Darstellung gekürzt — der Patch hat mehr als 120 Kanten)_

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `*~` — Multiplikation von Signalen (z. B. Gain) · Inlets: 0: Signal · 1: Faktor
- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `+~` — Addition von Signalen · Inlets: 0: Signal · 1: Summand
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `expr~` — Ausdruck auf Audiosignale · Inlets: 0: Signal 1 · 1: Signal 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hip~` — Hochpass · Inlets: 0: Signal · 1: Grenzfrequenz
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `line~` — Audio-Rampe auf einen Zielwert · Inlets: 0: Zielwert · 1: Dauer in ms
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `mtof` — MIDI-Note → Frequenz in Hz · Inlets: 0: MIDI-Note
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `outlet~` — Signal-Ausgang eines Unterpatches · Inlets: 0: Audiosignal
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `phasor~` — Sägezahn 0..1 als Phasenrampe · Inlets: 0: Frequenz
- `r` — Empfänger eines globalen Namens · Inlets: —
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `snapshot~` — wandelt ein Signal auf Anforderung in eine Zahl · Inlets: 0: Signal · 1: Bang
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `tabwrite~` — schreibt ein Signal in eine Tabelle · Inlets: 0: Start-Bang · 1: Signal · 2: Array-Name
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1
- `vcf~` — Bandpass mit Signalsteuerung · Inlets: 0: Signal · 1: Frequenz · 2: Q
- `vline~` — präzise Audio-Rampe mit Zeitplan · Inlets: 0: Zielwert, Dauer, Verzögerung als Liste

## Objekte

- `mtof`
- `*~` ×5
- `vline~`
- `/ 127`
- `inlet` ×9
- `phasor~` ×2
- `outlet~` ×2
- `loadbang` ×6
- `5 0 0 0 - - - 0` ×2
- `f \$1`
- `t b b` ×4
- `sel 0` ×4
- `pack 0 0 0`
- `5 1 200 0 - - - 0`
- `f \$2`
- `5 1 2000 0 - - - 0` ×2
- `f \$3`
- `tabwrite~ \$0-display`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×2
- `hip~ 5`
- `12`
- `350`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `expr if($f1 == 0 \, 0.5 \, $f1)`
- `clip 0 20000`
- `clip 0 2000`
- `clip 0 9000`
- `clip 0 127` ×2
- `+~ 50`
- `+ 1`
- `/ 256`
- `vcf~ 0.4` ×2
- `\$1 \$2 \, 0 \$3 \$2`
- `*~ 1.0005`
- `random 20`
- `/ 10`
- `+ 3`
- `s \$0-vib-rate`
- `line~`
- `\$1 \$2`
- `pack 0 0`
- `r \$0-gld`
- `f \$4`
- `clip 0 10000`
- `s \$0-gld`
- `f 0.75`
- `1500`
- `t b f b b`
- `10`
- `outlet`
- `snapshot~` ×2
- `metro 10`
- `metro 100`
- `+~ 1`
- `osc~ 4.5`
- `r \$0-vib-rate`
- `random 10`
- `+`
- `* 0.1`
- `f 4`
- `sig~ 1`
- `line`
- `0 \, \$1 400`
- `*~ 0.005`
- `expr~ $v1 - 0.5` ×2
- `*~ 0.8` ×2

