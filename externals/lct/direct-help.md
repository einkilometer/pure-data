# direct-help

Live Coding Toolkit for Pure Data (lct) · `Help-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/direct-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 36 |
| Verbindungen | 33 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Node rules determine when and where
to pass the pulse on to next.
Select the outlet , either 0 , 1 , 2 , or 3
Direct inlet to one of up to four outlets (0-3)
Pass on values to a selected outlet
Similified Example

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

tgl
└─▶ metro 0.25 120 permin  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ cycle, f 10  (inlet 0: Pitch)
        └─▶ direct #21  (inlet 0: Puls)
            ├─▶ bng #5  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ mod 4  (inlet 0: Wert (heiß))
            │   └─▶ sel 3  (inlet 0: Wert)
            │       └─▶ msg „1“ #10  (inlet 0: Bang löst Ausgabe aus)
            │           └─▶ s next  (inlet 0: Nachricht)
            ├─▶ bng #7  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ random 10  (inlet 0: Bang (heiß))
            │       └─▶ sel 0 2  (inlet 0: Wert)
            │           ├─▶ msg „0“ #8  (inlet 0: Bang löst Ausgabe aus)
            │           │   └─▶ s next  (inlet 0: Nachricht)
            │           └─▶ msg „2“  (inlet 0: Bang löst Ausgabe aus)
            │               └─▶ s next  (inlet 0: Nachricht)
            └─▶ bng #12  (inlet 0: beliebige Nachricht → Bang)
                └─▶ f  (inlet 0: setzen und ausgeben (heiß))
                    ├─▶ + 1  (inlet 0: Wert (heiß))
                    │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                    ├─▶ sel 7  (inlet 0: Wert)
                    │   ├─▶ msg „1“ #17  (inlet 0: Bang löst Ausgabe aus)
                    │   │   └─▶ s next  (inlet 0: Nachricht)
                    │   └─▶ msg „0“ #18  (inlet 0: Bang löst Ausgabe aus)
                    │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                    └─▶ floatatom #19  (inlet 0: Wert)

r next
└─▶ direct #21  (inlet 1)

floatatom #27
└─▶ direct #21  (inlet 1)

floatatom „Data“
└─▶ direct #28  (inlet 0: Puls)
    ├─▶ floatatom #31  (inlet 0: Wert)
    ├─▶ floatatom #32  (inlet 0: Wert)
    ├─▶ floatatom #33  (inlet 0: Wert)
    └─▶ floatatom #34  (inlet 0: Wert)

floatatom „Outlet“ [0–3]
└─▶ direct #28  (inlet 1)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `direct` — leitete Pulse nach Knotenregeln weiter (Transitionsnetz) · Inlets: 0: Puls
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `metro` — sendet regelmäßig Bangs · Inlets: 0: Start/Stopp (ungleich 0 startet) · 1: Intervall in ms (kalt)
- `mod` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `r` — Empfänger eines globalen Namens · Inlets: —
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
- `metro 0.25 120 permin`
- `cycle, f 10`
- `mod 4`
- `sel 3`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000`
- `random 10`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc` ×2
- `0` ×2
- `sel 0 2`
- `1` ×2
- `2`
- `s next`
- `f`
- `+ 1`
- `sel 7`
- `5 0 0 0 - - - 0` ×6
- `direct` ×2
- `r next`
- `5 0 0 2 Data - - 0`
- `5 0 3 2 Outlet - - 0`

