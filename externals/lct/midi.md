# midi

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 98 |
| Verbindungen | 105 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 4 |

## Beschreibung

pitch
velocity
Duration
Channel
MIDI Output
CC number
Pitch
Velocity
CC Val
Cc Val scaled
note off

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

inlet #0
└─▶ route float reset list  (inlet 0: Liste)
    ├─▶ int #32  (inlet 0: setzen und ausgeben (heiß))
    │   └─▶ floatatom #21  (inlet 0: Wert)
    │       └─▶ t f f  (inlet 0: Wert)
    │           ├─▶ spigot 1 #18  (inlet 0: Nachricht)
    │           │   ├─▶ t b f #27  (inlet 0: Wert)
    │           │   │   ├─▶ msg „1“  (inlet 0: Bang löst Ausgabe aus)
    │           │   │   │   └─▶ array set \$0-pitchState  (inlet 0)
    │           │   │   ├─▶ array set \$0-pitchState  (inlet 1)
    │           │   │   └─▶ pipe 200  (inlet 0: Wert (heiß))
    │           │   │       └─▶ t b f #28  (inlet 0: Wert)
    │           │   └─▶ makenote 100 200  (inlet 0: Note (heiß))
    │           │       ├─▶ noteout 1  (inlet 0: Note)
    │           │       └─▶ noteout 1  (inlet 1: Velocity)
    │           └─▶ array get \$0-pitchState 1  (inlet 0)
    │               └─▶ floatatom #22  (inlet 0: Wert)
    │                   └─▶ != 1  (inlet 0: Wert (heiß))
    │                       └─▶ floatatom #20  (inlet 0: Wert)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ Unterpatch #58  (inlet 0: je nach Inhalt)
    └─▶ Unterpatch #60  (inlet 0: je nach Inhalt)
        └─▶ int #32  (inlet 0: setzen und ausgeben (heiß))

inlet #1
└─▶ t f b f  (inlet 0: Wert)
    ├─▶ -  (inlet 0: Wert (heiß))
    │   └─▶ int #38  (inlet 0: setzen und ausgeben (heiß))
    │       └─▶ clip 0 127  (inlet 0: Wert)
    │           └─▶ makenote 100 200  (inlet 1: Velocity)
    ├─▶ random  (inlet 0: Bang (heiß))
    │   ├─▶ floatatom #35  (inlet 0: Wert)
    │   └─▶ / 10  (inlet 0: Wert (heiß))
    │       └─▶ -  (inlet 1: Subtrahend (kalt))
    └─▶ random  (inlet 1: Bereich N (kalt))

inlet #3
└─▶ floatatom #26  (inlet 0: Wert)
    ├─▶ pipe 200  (inlet 1: Verzögerung in ms)
    └─▶ makenote 100 200  (inlet 2: Dauer in ms)

inlet #4
├─▶ noteout 1  (inlet 2: Kanal)
└─▶ Unterpatch #58  (inlet 1)

loadbang #9
├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
│   ├─▶ expr if($f1 == 0 , 100 , $f1)  (inlet 0: variabler Eingang 1)
│   │   └─▶ clip 0 127  (inlet 0: Wert)
│   └─▶ expr if ($f2 < 1 , 1 , if ($f1 == $f2 , 1 , 0))
  (inlet 1: variabler Eingang 2)
│       └─▶ spigot 1 #53  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
│           ├─▶ outlet #46  (inlet 0: Wert)
│           └─▶ / 127  (inlet 0: Wert (heiß))
│               └─▶ outlet #47  (inlet 0: Wert)
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ expr if($f1 == 0 , 200 , $f1)  (inlet 0: variabler Eingang 1)
│       ├─▶ makenote 100 200  (inlet 2: Dauer in ms)
│       └─▶ pipe 200  (inlet 1: Verzögerung in ms)
└─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr if($f1 == 0 , 1 , $f1)  (inlet 0: variabler Eingang 1)
        └─▶ noteout 1  (inlet 2: Kanal)

notein
├─▶ outlet #43  (inlet 0: Wert)
└─▶ outlet #44  (inlet 0: Wert)

ctlin, f 6
├─▶ spigot 1 #53  (inlet 0: Nachricht)
└─▶ expr if ($f2 < 1 , 1 , if ($f1 == $f2 , 1 , 0))
  (inlet 0: variabler Eingang 1)

inlet #54
└─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
    └─▶ expr if ($f2 < 1 , 1 , if ($f1 == $f2 , 1 , 0))
  (inlet 1: variabler Eingang 2)

loadbang #57
└─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `!=` — Vergleich auf Ungleichheit → 0/1 · Inlets: 0: Wert (heiß) · 1: Vergleichswert (kalt)
- `-` — Subtraktion · Inlets: 0: Wert (heiß) · 1: Subtrahend (kalt)
- `/` — Division · Inlets: 0: Wert (heiß) · 1: Divisor (kalt)
- `array` — Datenarray (Tabelle im Graph) · Inlets: —
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `clip` — begrenzt Werte auf [min, max] · Inlets: 0: Wert · 1: untere Grenze · 2: obere Grenze
- `ctlin` — empfängt MIDI-Controller · Inlets: —
- `expr` — berechnet einen Ausdruck · Inlets: 0: variabler Eingang 1 · 1: variabler Eingang 2
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `int` — speichert eine Ganzzahl (wie f, rundet) · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen (kalt)
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `makenote` — erzeugt aus Note+Dauer Note-On und später Note-Off · Inlets: 0: Note (heiß) · 1: Velocity · 2: Dauer in ms
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `notein` — empfängt MIDI-Noten · Inlets: —
- `noteout` — sendet MIDI-Noten · Inlets: 0: Note · 1: Velocity · 2: Kanal
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pipe` — hält Werte eine Zeit lang zurück und gibt sie dann aus · Inlets: 0: Wert (heiß) · 1: Verzögerung in ms
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `restore` — Unterpatch/Graph (Box, deren Inhalt separat liegt) · Inlets: 0: je nach Inhalt
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `spigot` — Tor: lässt Nachrichten durch oder blockiert · Inlets: 0: Nachricht · 1: 0 = blockiert, ungleich 0 = durch (kalt)
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert

## Objekte

- `inlet` ×8
- `noteout 1`
- `loadbang` ×2
- `f \$1`
- `expr if($f1 == 0 \, 100 \, $f1)`
- `f \$2`
- `f \$3`
- `expr if($f1 == 0 \, 1 \, $f1)`
- `array set \$0-pitchState`
- `array get \$0-pitchState 1`
- `spigot 1` ×2
- `t f f`
- `5 0 0 0 - - - 0` ×14
- `!= 1`
- `1`
- `0` ×2
- `t b f` ×3
- `expr if($f1 == 0 \, 200 \, $f1)`
- `pipe 200`
- `makenote 100 200`
- `int` ×2
- `random`
- `t f b f`
- `/ 10`
- `-`
- `clip 0 127`
- `notein`
- `outlet` ×5
- `ctlin, f 6`
- `/ 127`
- `expr if ($f2 < 1 \, 1 \, if ($f1 == $f2 \, 1 \, 0))`
- `f \$4`
- `midiout`
- `until`
- `f`
- `+ 1`
- `127`
- `+ 0`
- `128`
- `5 0 15 2 Chan - - 0`
- `pack 128 60 0`
- `t f b`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×2
- `list split 1` ×8
- `route float reset list`

