# ramp

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/ramp.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 10 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

value
duration (ms)

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #1
└─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    └─▶ msg „\$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ line 0 1  (inlet 0: Zielwert)
            └─▶ outlet  (inlet 0: Wert)

inlet #4
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ pack  (inlet 1: Wert 2 (kalt))
        └─▶ msg „\$1 \$2“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben

loadbang
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ pack  (inlet 1: Wert 2 (kalt))  … bereits oben
```

**Beteiligte Klassen**

- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `line` — Rampe auf einen Zielwert im Steuerfluss · Inlets: 0: Zielwert · 1: Dauer in ms · 2: Startwert
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)

## Objekte

- `line 0 1`
- `inlet` ×2
- `\$1 \$2`
- `pack`
- `f \$1`
- `loadbang`
- `outlet`

