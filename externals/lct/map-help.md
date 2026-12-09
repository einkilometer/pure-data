# map-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/map-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 8 |
| Verbindungen | 6 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Map input that ranges from param 1 to param 2 to an output

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 84 0.25  (inlet 0: Start/Stopp)
    └─▶ bng  (inlet 0: beliebige Nachricht → Bang)

ctlin 80
└─▶ floatatom „MIDI“  (inlet 0: Wert)
    └─▶ map 0 127 60 250  (inlet 0: Wert)
        └─▶ floatatom „Mapped“  (inlet 0: Wert)
            └─▶ tempo 84 0.25  (inlet 1: BPM (kalt))
                └─▶ bng  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

**Beteiligte Klassen**

- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `ctlin` — empfängt MIDI-Controller · Inlets: —
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `map` — bildet einen Eingangsbereich auf einen Ausgangsbereich ab · Inlets: 0: Wert · 1: Eingang min · 2: Eingang max · 3: Ausgang min · 4: Ausgang max
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `tempo 84 0.25`
- `ctlin 80`
- `5 0 0 1 MIDI\ value - - 0`
- `5 0 0 1 Mapped\ value - - 0`
- `map 0 127 60 250`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`

