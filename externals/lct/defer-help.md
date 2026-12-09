# defer-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/defer-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 11 |
| Verbindungen | 10 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Schedule an event into the future
by delaying it by a number of beats.

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

floatatom „data“ [30–90]
├─▶ defer 120 4  (inlet 0: Wert (wird verzögert gesendet))
│   └─▶ floatatom  (inlet 0: Wert)
│       └─▶ mtof  (inlet 0: MIDI-Note)
│           └─▶ osc~  (inlet 0: Frequenz)
│               ├─▶ out~ 0.1  (inlet 0: Audiosignal)
│               └─▶ out~ 0.1  (inlet 1: Volume)
└─▶ mtof  (inlet 0: MIDI-Note)
    └─▶ osc~  (inlet 0: Frequenz)  … bereits oben

floatatom „beats“
└─▶ defer 120 4  (inlet 2: Beats (kalt))
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben

floatatom „BPM“
└─▶ defer 120 4  (inlet 1: Tempo in BPM (kalt))
    └─▶ floatatom  (inlet 0: Wert)  … bereits oben

floatatom „Vol“ [0–1]
└─▶ out~ 0.1  (inlet 2)
```

**Beteiligte Klassen**

- `defer` — verzögert die Ausführung um Beats (Tempo/Beats als Inlets) · Inlets: 0: Wert (wird verzögert gesendet) · 1: Tempo in BPM (kalt) · 2: Beats (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `mtof` — MIDI-Note → Frequenz in Hz · Inlets: 0: MIDI-Note
- `osc~` — Sinusoszillator · Inlets: 0: Frequenz
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume

## Objekte

- `5 30 90 2 data - - 0`
- `5 0 0 0 - - - 0`
- `5 0 0 2 beats - - 0`
- `5 0 0 2 BPM - - 0`
- `defer 120 4`
- `osc~`
- `mtof`
- `5 0 1 1 Vol - - 0`
- `out~ 0.1`

