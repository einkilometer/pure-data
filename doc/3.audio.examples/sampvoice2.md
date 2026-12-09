# sampvoice2

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice2.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice2.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice2.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 52 |
| Verbindungen | 59 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

pitch in halftones
amplitude (dB)
sample number
start location (msec)
rise time (msec)
decay time (msec)
ARGUMENTS FOR NOTE ON:
note-on
note-off
This is an abstraction used by the polyphonic sampler , version 2 , which takes separate note-on and note-off messages. Unlike [sampvoice] (the first version) , there is no "duration" field , and the amplitude and pitch fields are reversed to make it easy to separate note-on from note-off messages (which have amplitude zero.), f 71
(Zero amplitude means note off other parameters are ignored.), f 31

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet
└─▶ route 0  (inlet 0: Liste)
    ├─▶ b  (inlet 0: beliebige Nachricht → Bang)
    │   └─▶ f #12  (inlet 0: setzen und ausgeben (heiß))
    │       └─▶ msg „0 \$1“  (inlet 0: Bang löst Ausgabe aus)
    │           └─▶ unpack f f  (inlet 0: Liste)
    │               ├─▶ dbtorms  (inlet 0: dB)
    │               │   └─▶ sqrt #5  (inlet 0: Wert (heiß))
    │               │       └─▶ sqrt #6  (inlet 0: Wert (heiß))
    │               └─▶ line~  (inlet 1: Dauer in ms)
    │                   ├─▶ *~ #9  (inlet 0: Signal)
    │                   │   ├─▶ *~ #10  (inlet 0: Signal)
    │                   │   └─▶ *~ #10  (inlet 1: Faktor)
    │                   └─▶ *~ #9  (inlet 1: Faktor)
    │                       ├─▶ *~ #10  (inlet 0: Signal)  … bereits oben
    │                       └─▶ *~ #10  (inlet 1: Faktor)  … bereits oben
    └─▶ unpack f f f f f f  (inlet 0: Liste)
        ├─▶ f #16  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ pack f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │       ├─▶ msg „1 5“  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ vline~ #41  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │       │       └─▶ *~ #0  (inlet 1: Faktor)
        │       │           └─▶ *~ #8  (inlet 0: Signal)
        │       ├─▶ msg „0 , \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ unpack f f  (inlet 0: Liste)
        │       │       ├─▶ dbtorms  (inlet 0: dB)  … bereits oben
        │       │       └─▶ line~  (inlet 1: Dauer in ms)  … bereits oben
        │       ├─▶ msg „\$3 , \$4 1e+07“  (inlet 0: Bang löst Ausgabe aus)
        │       │   └─▶ vline~ #40  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │       │       └─▶ tabread4~  (inlet 0: Index (Signal))
        │       │           └─▶ *~ #0  (inlet 0: Signal)
        │       └─▶ msg „\$5“  (inlet 0: Bang löst Ausgabe aus)
        │           └─▶ makefilename sample%d  (inlet 0: Zahl)
        │               └─▶ msg „set \$1“  (inlet 0: Bang löst Ausgabe aus)
        │                   └─▶ tabread4~  (inlet 0: Index (Signal))
        ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
        │   ├─▶ delay 5  (inlet 0: Bang)
        │   │   └─▶ t b b b  (inlet 0: Wert)
        │   │       ├─▶ f #16  (inlet 0: setzen und ausgeben (heiß))
        │   │       │   └─▶ pack f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
        │   │       ├─▶ f #17  (inlet 0: setzen und ausgeben (heiß))
        │   │       │   └─▶ mtof  (inlet 0: MIDI-Note)
        │   │       │       └─▶ / 261.62  (inlet 0: Wert (heiß))
        │   │       ├─▶ f #13  (inlet 0: setzen und ausgeben (heiß))
        │   │       │   └─▶ pack f f f f f  (inlet 1: Wert 2 (kalt))
        │   │       │       ├─▶ msg „1 5“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   │       │       ├─▶ msg „0 , \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   │       │       ├─▶ msg „\$3 , \$4 1e+07“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   │       │       └─▶ msg „\$5“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   │       ├─▶ f #14  (inlet 0: setzen und ausgeben (heiß))
        │   │       │   └─▶ * 48  (inlet 0: Wert (heiß))
        │   │       │       └─▶ + 1  (inlet 0: Wert (heiß))
        │   │       └─▶ f #15  (inlet 0: setzen und ausgeben (heiß))
        │   │           └─▶ pack f f f f f  (inlet 4)
        │   │               ├─▶ msg „1 5“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   │               ├─▶ msg „0 , \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   │               ├─▶ msg „\$3 , \$4 1e+07“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   │               └─▶ msg „\$5“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        │   └─▶ msg „0 5“  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ vline~ #41  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
        │           └─▶ *~ #0  (inlet 1: Faktor)  … bereits oben
        ├─▶ f #17  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ mtof  (inlet 0: MIDI-Note)  … bereits oben
        ├─▶ f #15  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ pack f f f f f  (inlet 4)  … bereits oben
        ├─▶ f #14  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ * 48  (inlet 0: Wert (heiß))  … bereits oben
        ├─▶ f #13  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │   └─▶ pack f f f f f  (inlet 1: Wert 2 (kalt))  … bereits oben
        └─▶ f #12  (inlet 1: nur setzen, ohne Ausgabe (kalt))
            └─▶ msg „0 \$1“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
```

## Objekte

- `*~` ×4
- `outlet~`
- `makefilename sample%d`
- `set \$1`
- `dbtorms`
- `sqrt` ×2
- `line~`
- `delay 5`
- `f` ×6
- `mtof`
- `/ 261.62`
- `+`
- `t b b b`
- `+ 1`
- `0 5`
- `1 5`
- `0 \, \$1 \$2`
- `\$3 \, \$4 1e+07`
- `\$5`
- `0 \$1`
- `inlet`
- `route 0`
- `vline~` ×2
- `unpack f f f f f f`
- `pack f f f f f`
- `unpack f f`
- `b`
- `tabread4~`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `* 4.8e+08`
- `* 48`

