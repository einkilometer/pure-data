# periodic-drums

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/periodic-drums.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/periodic-drums.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/periodic-drums.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 6 |
| Verbindungen | 6 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

tgl
└─▶ tempo 120 0.5  (inlet 0: Start/Stopp)
    └─▶ periodic 4 42 4  (inlet 0: Bereich)
        └─▶ floatatom  (inlet 0: Wert)
            └─▶ drums~, f 10  (inlet 0: Trigger)
                ├─▶ out~ 0.1  (inlet 0: Audiosignal)
                └─▶ out~ 0.1  (inlet 1: Volume)
```

**Beteiligte Klassen**

- `drums~` — synthetisches Schlagzeug · Inlets: 0: Trigger · 1: Level
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `periodic` — periodische Wellenform um eine Mitte · Inlets: 0: Bereich · 1: Mitte
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `5 0 0 0 - - - 0`
- `out~ 0.1`
- `tempo 120 0.5`
- `drums~, f 10`
- `periodic 4 42 4`

