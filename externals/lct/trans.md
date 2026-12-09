# trans

Live Coding Toolkit for Pure Data (lct) · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/trans.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 43 |
| Verbindungen | 63 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

_(keine Kommentare im Patch)_

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #6
└─▶ route float list  (inlet 0: Liste)
    ├─▶ + 0 #17  (inlet 0: Wert (heiß))
    │   └─▶ outlet  (inlet 0: Wert)
    └─▶ t b b b l  (inlet 0: Wert)
        ├─▶ msg „bang“ #8  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ list store 1 2, f 16  (inlet 0: beliebige Nachricht)
        │       └─▶ listbox  (inlet 0: Liste)
        │           └─▶ outlet  (inlet 0: Wert)
        ├─▶ until  (inlet 0: Anzahl)
        │   └─▶ f  (inlet 0: setzen und ausgeben (heiß))
        │       ├─▶ + 1  (inlet 0: Wert (heiß))
        │       │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       └─▶ msg „get \$1 1“  (inlet 0: Bang löst Ausgabe aus)
        │           └─▶ list store  (inlet 0: beliebige Nachricht)
        │               ├─▶ + 0 #14  (inlet 0: Wert (heiß))
        │               │   └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 0: Pitch)
        │               └─▶ until  (inlet 1: Start-Bang)
        ├─▶ msg „0, f 2“  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
        │       ├─▶ + 1  (inlet 0: Wert (heiß))  … bereits oben
        │       └─▶ msg „get \$1 1“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
        ├─▶ msg „bang“ #9  (inlet 0: Bang löst Ausgabe aus)
        │   └─▶ list store 1 2, f 16  (inlet 1)
        │       └─▶ listbox  (inlet 0: Liste)  … bereits oben
        └─▶ list store  (inlet 1)
            ├─▶ + 0 #14  (inlet 0: Wert (heiß))  … bereits oben
            └─▶ until  (inlet 1: Start-Bang)  … bereits oben

inlet #15
└─▶ floatatom  (inlet 0: Wert)
    ├─▶ + 0 #14  (inlet 1: Summand (kalt))
    │   └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 0: Pitch)  … bereits oben
    └─▶ + 0 #17  (inlet 1: Summand (kalt))
        └─▶ outlet  (inlet 0: Wert)  … bereits oben

loadbang #20
└─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom  (inlet 0: Wert)
        ├─▶ + 0 #14  (inlet 1: Summand (kalt))  … bereits oben
        └─▶ + 0 #17  (inlet 1: Summand (kalt))  … bereits oben

inlet #22
└─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 1: Tonklassenliste)
    └─▶ msg „append \$1“  (inlet 0: Bang löst Ausgabe aus)
        └─▶ list store 1 2, f 16  (inlet 0: beliebige Nachricht)
            └─▶ listbox  (inlet 0: Liste)  … bereits oben

loadbang #23
├─▶ f \$2  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pipe 10  (inlet 0: Wert (heiß))
│       └─▶ spigot 0  (inlet 0: Nachricht)
│           └─▶ t b f  (inlet 0: Wert)
│               ├─▶ msg „0 0 0 0 0 0 0 0 0 0 0 0“  (inlet 0: Bang löst Ausgabe aus)
│               │   └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 1: Tonklassenliste)
│               │       └─▶ msg „append \$1“  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
│               └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
│                   └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)
│                       └─▶ msg „0 0 0 0 0 0 0 0 0 0 0 0“  (inlet 0: Bang löst Ausgabe aus)
│                           └─▶ quant 0 1 2 3 4 5 6 7 8 9 10 11  (inlet 1: Tonklassenliste)  … bereits oben
├─▶ f \$3  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ sel 0  (inlet 0: Wert)
│       ├─▶ spigot 0  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))
│       │   └─▶ t b f  (inlet 0: Wert)  … bereits oben
│       └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 1: Wert 2 (kalt))
│           └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 2: Wert 3 (kalt))
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$5  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 3)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$6  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 4)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$7  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 5)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$8  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 6)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
├─▶ f \$9  (inlet 0: setzen und ausgeben (heiß))
│   └─▶ pack 0 0 0 0 0 0 0 0 0 0 0 0  (inlet 7)
│       └─▶ msg „set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 “  (inlet 0: Bang löst Ausgabe aus)  … bereits oben
```

_(Darstellung gekürzt — der Patch hat mehr als 90 Kanten)_

**Beteiligte Klassen**

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `inlet` — Eingang eines Unterpatches · Inlets: —
- `list` — prüft, ob die Eingabe eine Liste ist · Inlets: 0: beliebige Nachricht
- `listbox` — Listenfeld (Eingabe/Anzeige) · Inlets: 0: Liste
- `loadbang` — sendet beim Laden des Patches einen Bang · Inlets: —
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `outlet` — Ausgang eines Unterpatches · Inlets: 0: Wert
- `pack` — bündelt Werte zu einer Liste · Inlets: 0: Wert 1 (heiß, löst Ausgabe aus) · 1: Wert 2 (kalt) · 2: Wert 3 (kalt)
- `pipe` — hält Werte eine Zeit lang zurück und gibt sie dann aus · Inlets: 0: Wert (heiß) · 1: Verzögerung in ms
- `quant` — quantisiert Pitches auf eine Tonklassenliste · Inlets: 0: Pitch · 1: Tonklassenliste
- `route` — verteilt Listen nach erstem Element auf Outlets · Inlets: 0: Liste
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `spigot` — Tor: lässt Nachrichten durch oder blockiert · Inlets: 0: Nachricht · 1: 0 = blockiert, ungleich 0 = durch (kalt)
- `t` — verteilt die Eingabe auf mehrere Outlets · Inlets: 0: Wert
- `until` — wiederholt einen Bang N-mal · Inlets: 0: Anzahl · 1: Start-Bang

## Objekte

- `until`
- `list store`
- `f`
- `+ 1`
- `0, f 2`
- `get \$1 1`
- `inlet` ×3
- `append \$1`
- `bang` ×2
- `list store 1 2, f 16`
- `35 0 0 0 - - - 0`
- `outlet`
- `t b b b l`
- `+ 0` ×2
- `5 0 0 0 - - - 0`
- `route float list`
- `f \$1`
- `loadbang` ×2
- `quant 0 1 2 3 4 5 6 7 8 9 10 11`
- `pack 0 0 0 0 0 0 0 0 0 0 0 0`
- `set \$1 \$2 \$3 \$4 \$5 \$6 \$7 \$8 \$9 \$10 \$11 \$12`
- `0 0 0 0 0 0 0 0 0 0 0 0`
- `f \$2`
- `f \$3`
- `f \$4`
- `f \$5`
- `f \$6`
- `f \$7`
- `f \$8`
- `f \$9`
- `f \$10`
- `f \$11`
- `f \$12`
- `f \$13`
- `pipe 10`
- `t b f`
- `spigot 0`
- `sel 0`

