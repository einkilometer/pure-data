# echo~-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/echo~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 15 |
| Verbindungen | 17 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Automate echo
Stereo audio feddback delay line

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ metro 500  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ rand 36 4 24 48  (inlet 0: Bang)
        ├─▶ * 2  (inlet 0: Wert (heiß))
        │   └─▶ polyfm~, f 10  (inlet 1: Velocity)
        │       ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │       ├─▶ echo~ 125 0.35 0.6  (inlet 0: Signal)
        │       │   ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        │       │   └─▶ out~ 0.1  (inlet 1: Volume)
        │       ├─▶ out~ 0.1  (inlet 1: Volume)
        │       └─▶ echo~ 125 0.35 0.6  (inlet 1: Verzögerung)
        │           ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
        │           └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
        └─▶ polyfm~, f 10  (inlet 0: Pitch (Inlet 1))
            ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
            ├─▶ echo~ 125 0.35 0.6  (inlet 0: Signal)  … bereits oben
            ├─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben
            └─▶ echo~ 125 0.35 0.6  (inlet 1: Verzögerung)  … bereits oben

floatatom „Level“ [0–1]
└─▶ echo~ 125 0.35 0.6  (inlet 3)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

floatatom „Feedback“ [0–1]
└─▶ echo~ 125 0.35 0.6  (inlet 4)
    ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
    └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

msg „1450 2000“
└─▶ line  (inlet 0: Zielwert)
    └─▶ floatatom „Time“  (inlet 0: Wert)
        └─▶ echo~ 125 0.35 0.6  (inlet 2: Rückkopplung)
            ├─▶ out~ 0.1  (inlet 0: Audiosignal)  … bereits oben
            └─▶ out~ 0.1  (inlet 1: Volume)  … bereits oben

msg „100 5000“
└─▶ line  (inlet 0: Zielwert)
    └─▶ floatatom „Time“  (inlet 0: Wert)  … bereits oben
```

**Beteiligte Klassen**

- `*` — Multiplikation · Inlets: 0: Wert (heiß) · 1: Faktor (kalt)
- `echo~` — Stereo-Echo mit Rückkopplung · Inlets: 0: Signal · 1: Verzögerung · 2: Rückkopplung
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `line` — Rampe auf einen Zielwert im Steuerfluss · Inlets: 0: Zielwert · 1: Dauer in ms · 2: Startwert
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `polyfm~` — 4-stimmiger polyphoner FM-Synth · Inlets: 0: Pitch (Inlet 1) · 1: Velocity · 2: Trigger
- `rand` — Zufallswert (linear oder normalverteilt) · Inlets: 0: Bang · 1: Bereich
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `5 0 0 1 Time\ (0-2000\ ms) - - 0`
- `5 0 1 1 Level\ (0-1) - - 0`
- `5 0 1 1 Feedback\ (0-1) - - 0`
- `1450 2000`
- `line`
- `100 5000`
- `polyfm~, f 10`
- `out~ 0.1`
- `metro 500`
- `* 2`
- `rand 36 4 24 48`
- `echo~ 125 0.35 0.6`

