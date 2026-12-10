# makenote-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makenote-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makenote-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/makenote-help.pd.txt#L1>

_54 Objekte · 12 Verbindungen · Tiefe 1 · 2 Canvas-Ebene(n)_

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

