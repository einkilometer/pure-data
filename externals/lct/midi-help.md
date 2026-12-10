# midi-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/midi-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 17 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

outlet = pitch , velocity , cc val , c val (0-1)
Inlet will prevent retriggering of sounding notes
Manages MIDI input and output in one place
Best to use for one or the other if adding args
CC Channel is ignored
args = velocity , duration , channel , CC numb
inlets = Pitch , Velocity , Duration , Channel ,
reset meaage - sends note-off to all pitches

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

tgl
└─▶ tempo 90 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle 60 100 1  (inlet 0: Pitch)
        ├─▶ midi 100 240 1 21  (inlet 0: je nach Konfiguration)
        │   └─▶ floatatom „CC“  (inlet 0: Wert)
        └─▶ midi 100 240 1 21  (inlet 1)

floatatom „BPM“ [0–300]
└─▶ tempo 90 0.25  (inlet 1: BPM (kalt))

msg „loadbang“
└─▶ msg „64 66 71 73 74 66 64 73 71 66 74 73“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ cycle 60 100 1  (inlet 1: Velocity)

msg „reset“
└─▶ midi 100 240 1 21  (inlet 0: je nach Konfiguration)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `midi` — MIDI-Eingang des Toolkits (Pitch/Velocity) · Inlets: 0: je nach Konfiguration
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `64 66 71 73 74 66 64 73 71 66 74 73`
- `cycle 60 100 1`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `5 0 300 1 BPM - - 0`
- `tempo 90 0.25`
- `5 0 0 1 CC\ out - - 0`
- `midi 100 240 1 21`
- `loadbang`
- `reset`

