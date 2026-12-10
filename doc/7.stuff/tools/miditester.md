# miditester

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/miditester.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/miditester.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/miditester.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 104 |
| Verbindungen | 93 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 8 |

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

bng
└─▶ Unterpatch #4  (inlet 0: je nach Inhalt)
    └─▶ Unterpatch #5  (inlet 0: je nach Inhalt)
        └─▶ Unterpatch #6  (inlet 0: je nach Inhalt)
```

## Objekte

- `midiin` ×3
- `moses 128` ×2
- `moses 144`
- `moses 160`
- `moses 176`
- `moses 192`
- `moses 208`
- `moses 224`
- `moses 240`
- `r #notein`
- `r #polytouchin`
- `r #ctlin`
- `r #pgmin`
- `r #touchin`
- `r #bendin`
- `print notein`
- `print polytouchin`
- `print ctlin`
- `print pgmin`
- `print touchin`
- `print bendin`
- `noteoff \$1`
- `noteon \$1`
- `polytouch \$1`
- `touch \$1`
- `bend \$1`
- `print midiin` ×3
- `ctl \$1`
- `pgm \$1`
- `sysexin`
- `route 241 242 243 246`
- `route 240 247`
- `end 247`
- `start 240`
- `timecode 241`
- `songpos 242`
- `song 243`
- `tunerequest 246`
- `print sysexin`
- `midirealtimein`
- `route 248 250 251 252 254 255`
- `clock 248`
- `start 250`
- `continue 251`
- `stop 252`
- `activesense 254`
- `systemreset 255`
- `print midirealtimein`
- `sel 240 247`
- `0`
- `1`
- `spigot 1`
- `inlet` ×3
- `outlet` ×2
- `polytouchout`
- `t a a` ×3
- `noteout`
- `ctlout`
- `pgmout`
- `touchout`
- `bendout`
- `t b b` ×2
- `print -n`
- `route noteon: polytouch: control: program: touch: bend:`
- `noteout: 64 65 1 \, noteout: 66 0 1 \, polytouchout: 67 68 1 \, ctlout: 69 70 1 \, pgmout: 71 1 \, touchout: 72 1 \, bendout: -8119 1 \, noteout: 64 0 1`
- `delay 20`
- `sysex 240 1 2 3 4 5 247 \, timecode 241 10 \, songpos 242 20 30 \, song 243 40 \, tunerequest 246`
- `midiout` ×2
- `list split 1` ×2
- `print midiout` ×2
- `delay 40`
- `clock 248 \, start 250 \, continue 251 \, stop 252 \, activesense 254 \, systemreset 255`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`

