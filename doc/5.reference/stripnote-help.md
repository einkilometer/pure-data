# stripnote-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/stripnote-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/stripnote-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/stripnote-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 36 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

updated for Pd version 0.28
see also:
- strip "note off" messages
float - MIDI pitch.
float - MIDI pitch., f 23
float - MIDI velocity., f 23
- strip "note off" messages
NONE
float - MIDI velocity (no output if equal to zero).
<= click
<-- note off ignored
[stripnote] ignores note-off (zero-velocity) messages from a stream of MIDI-style note message and passes the others through unchanged. It can deal with any kind of number (negative , floats , whatever) even though MIDI values need to be integers from 0 to 127!, f 63
The left inlet takes the note number and the right inlet takes velocity values. Alternatively , you can send it a list that spreads the values through the inlets (as is common in Pd)., f 63
This object is very useful if you want a Note-On message to trigger something in Pd but you don't want a Note-Off to trigger anything when you release the note., f 63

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

msg „34.5 67.8“
└─▶ stripnote, f 11  (inlet 0: Note)
    ├─▶ floatatom #8  (inlet 0: Wert)
    │   └─▶ print x1  (inlet 0: beliebige Nachricht)
    └─▶ floatatom #9  (inlet 0: Wert)
        └─▶ print x2  (inlet 0: beliebige Nachricht)

msg „70 127“
└─▶ stripnote, f 11  (inlet 0: Note)

msg „70 0“
└─▶ stripnote, f 11  (inlet 0: Note)
```

## Objekte

- `print x1`
- `print x2`
- `stripnote, f 11`
- `34.5 67.8`
- `makenote`
- `stripnote` ×2
- `5 0 0 0 - - - 0` ×2
- `70 127`
- `70 0`
- `cnv 5 500 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 500 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 500 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 1 500 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 1 500 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0` ×2
- `cnv 5 500 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 490 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2

