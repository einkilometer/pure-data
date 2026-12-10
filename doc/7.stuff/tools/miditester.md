# miditester

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/miditester.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/miditester.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/miditester.pd.txt#L1>

_104 Objekte · 93 Verbindungen · Tiefe 1 · 8 Canvas-Ebene(n)_

## Beschreibung

249 & 253 are reserved messages 3 & 4 which are currently not used by the midi spec
data bytes , filter sysex bytes
pd pitchbend range is -8192 to 8192
so -8119 will show up as two bytes: 73 0 or 0x49 0x00
sysex start: 240
sysex end: 247
send
send
receive
Test patch which sends & receives all MIDI messages.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng
└─▶ Unterpatch #4  (inlet 0: je nach Inhalt)
    └─▶ Unterpatch #5  (inlet 0: je nach Inhalt)
        └─▶ Unterpatch #6  (inlet 0: je nach Inhalt)
```

