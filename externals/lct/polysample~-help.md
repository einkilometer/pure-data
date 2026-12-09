# polysample~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/polysample~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 26 |
| Verbindungen | 21 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Either 1 or 60 is normal speed
Play 4 notes
An 8 voice version of sample~
All voices share the one sample
Chord

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

bng
└─▶ polysample~ samples/hello.wav  (inlet 0: Pitch/Note)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)
    └─▶ out~ 0.1  (inlet 1: Volume)

msg „samples/hello.wav“
└─▶ polysample~ samples/hello.wav  (inlet 2)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

msg „samples/C4EP.wav“
└─▶ polysample~ samples/hello.wav  (inlet 2)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Speed“ [0–127]
└─▶ polysample~ samples/hello.wav  (inlet 3)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Start“ [0–1]
└─▶ polysample~ samples/hello.wav  (inlet 4)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „End“ [0–1]
└─▶ polysample~ samples/hello.wav  (inlet 5)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Vel“ [0–127]
└─▶ polysample~ samples/hello.wav  (inlet 1: Trigger)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

tgl
└─▶ tempo 120 1  (inlet 0: Start/Stopp)
    └─▶ msg „4“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ until  (inlet 0: Anzahl)
            └─▶ t b b  (inlet 0: Wert)
                ├─▶ random 36  (inlet 0: Bang (heiß))
                │   └─▶ + 36  (inlet 0: Wert (heiß))
                │       └─▶ quant 0 2 4 7 9  (inlet 0: Pitch)
                │           └─▶ polysample~ samples/hello.wav  (inlet 0: Pitch/Note)
                └─▶ random 50  (inlet 0: Bang (heiß))
                    └─▶ + 60  (inlet 0: Wert (heiß))

msg „60 64 67“
└─▶ polysample~ samples/hello.wav  (inlet 0: Pitch/Note)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Pitch“
└─▶ polysample~ samples/hello.wav  (inlet 0: Pitch/Note)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
```

**Beteiligte Klassen**

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `polysample~` — 4-stimmige Sample-Wiedergabe · Inlets: 0: Pitch/Note · 1: Trigger
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1
- `until` — wiederholt einen Bang N-mal · Inlets: 0: Anzahl · 1: Start-Bang

## Objekte

- `bng 15 250 50 0 empty empty empty 17 7 0 10 #c6ffc7 #000000`
- `out~ 0.1`
- `samples/hello.wav`
- `samples/C4EP.wav`
- `5 0 127 2 Speed\ (0.1-11.9\ &\ 12\ -\ 127) - -`
- `5 0 1 2 Start\ Pos\ (0-1) - - 0`
- `5 0 1 2 End\ Pos\ (0-1) - - 0`
- `5 0 127 2 Vel\ (0-127) - - 0`
- `4`
- `until`
- `t b b`
- `random 36`
- `quant 0 2 4 7 9`
- `+ 36`
- `random 50`
- `+ 60`
- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `tempo 120 1`
- `polysample~ samples/hello.wav`
- `60 64 67`
- `5 0 0 3 Pitch\ as\ speed - - 0`

