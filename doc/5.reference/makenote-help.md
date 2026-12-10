# makenote-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makenote-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makenote-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makenote-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 54 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

numbers at left are "pitches" which may be integers or not., f 30
duration in milliseconds
creation arguments initialize velocity and duration, f 29
updated for Pd version 0.33
see also:
"velocity" (also may be integer or not)
float - MIDI pitch., f 39
float - MIDI velocity.
float - MIDI note duratin in ms.
float - MIDI pitch., f 33
1) float - initial velocity value (default 0).
2) float - initial duration value (default 0).
float - MIDI velocity., f 33
clear - clear memory., f 39
stop - flush hanging note on messages.
- schedule delayed "note off" message for a note-on, f 58
<= click
-
[makenote] makes MIDI-style note-on/note-off pairs , which you can use for MIDI output or to drive note-like processes within Pd. It can deal with any numbers (negative , floats , whatever) even though MIDI values need to be integers from 0 to 127!, f 63
clear memory
flush hanging note on messages
schedule delayed "note off" message for a note-on, f 27
The left inlet takes pitch , the mid inlet takes velocity and the right inlet takes duration. You can also send a list which gets spread at inlets (as is common in Pd)., f 63
pitch , velocity and duration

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

floatatom #0
└─▶ makenote 100 2500  (inlet 2: Dauer in ms)
    ├─▶ floatatom #10  (inlet 0: Wert)
    │   └─▶ print pitch  (inlet 0: beliebige Nachricht)
    └─▶ floatatom #11  (inlet 0: Wert)
        └─▶ print velocity  (inlet 0: beliebige Nachricht)

floatatom #1
└─▶ makenote 100 2500  (inlet 1: Velocity)

msg „60“
└─▶ floatatom #30  (inlet 0: Wert)
    └─▶ makenote 100 2500  (inlet 0: Note (heiß))

msg „stop“
└─▶ makenote 100 2500  (inlet 0: Note (heiß))

msg „clear“
└─▶ makenote 100 2500  (inlet 0: Note (heiß))

msg „70.5“
└─▶ floatatom #30  (inlet 0: Wert)

msg „69 127 500“
└─▶ makenote 100 2500  (inlet 0: Note (heiß))
```

## Objekte

- `5 0 0 0 - - - 0` ×5
- `60`
- `makenote` ×2
- `stripnote`
- `print pitch`
- `print velocity`
- `bag`
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 490 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `noteout`
- `stop`
- `clear`
- `70.5`
- `makenote 100 2500`
- `69 127 500`

