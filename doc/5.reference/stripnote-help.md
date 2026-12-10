# stripnote-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/stripnote-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/stripnote-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/stripnote-help.pd.txt#L1>

_36 Objekte · 7 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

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

