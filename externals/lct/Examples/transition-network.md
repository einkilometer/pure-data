# transition-network

Live Coding Toolkit for Pure Data (lct) / Examples · `Beispiel-Patch`

**Autor/Lizenz:** Andrew R. Brown (MIT) · **Repository:** <https://github.com/algomusic/Live-Coding-Toolkit-for-Pure-Data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/transition-network.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/transition-network.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/externals/lct/Examples/transition-network.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 35 |
| Verbindungen | 38 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

Uses 'direct' to create a transition network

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
└─▶ tempo 120 0.25  (inlet 0: Start/Stopp)
    └─▶ cycle, f 10  (inlet 0: Pitch)
        └─▶ direct  (inlet 0: Puls)
            ├─▶ bng #4  (inlet 0: beliebige Nachricht → Bang)
            │   └─▶ s k  (inlet 0: Nachricht)
            ├─▶ mod 4  (inlet 0: Wert (heiß))
            │   └─▶ sel 3  (inlet 0: Wert)
            │       └─▶ msg „1“ #9  (inlet 0: Bang löst Ausgabe aus)
            │           └─▶ s next  (inlet 0: Nachricht)
            ├─▶ bng #6  (inlet 0: beliebige Nachricht → Bang)
            │   ├─▶ random 10  (inlet 0: Bang (heiß))
            │   │   └─▶ sel 0 2  (inlet 0: Wert)
            │   │       ├─▶ msg „0“ #7  (inlet 0: Bang löst Ausgabe aus)
            │   │       │   └─▶ s next  (inlet 0: Nachricht)
            │   │       └─▶ msg „2“  (inlet 0: Bang löst Ausgabe aus)
            │   │           └─▶ s next  (inlet 0: Nachricht)
            │   └─▶ s s  (inlet 0: Nachricht)
            └─▶ bng #11  (inlet 0: beliebige Nachricht → Bang)
                ├─▶ f  (inlet 0: setzen und ausgeben (heiß))
                │   ├─▶ + 1  (inlet 0: Wert (heiß))
                │   │   └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                │   ├─▶ sel 7  (inlet 0: Wert)
                │   │   ├─▶ msg „1“ #17  (inlet 0: Bang löst Ausgabe aus)
                │   │   │   └─▶ s next  (inlet 0: Nachricht)
                │   │   └─▶ msg „0“ #18  (inlet 0: Bang löst Ausgabe aus)
                │   │       └─▶ f  (inlet 1: nur setzen, ohne Ausgabe (kalt))
                │   └─▶ floatatom  (inlet 0: Wert)
                └─▶ s h  (inlet 0: Nachricht)

r next
└─▶ direct  (inlet 1)

r k
└─▶ msg „36“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ drums~, f 9  (inlet 0: Trigger)
        ├─▶ out~ 0.1  (inlet 0: Audiosignal)
        └─▶ out~ 0.1  (inlet 1: Volume)

r s
└─▶ msg „38“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ drums~, f 9  (inlet 1: Level)

r h
└─▶ msg „42“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ drums~, f 9  (inlet 2)

hsl
└─▶ out~ 0.1  (inlet 2)
```

## Klassen in diesem Patch

Kurzrolle der beteiligten Klassen; die vollständige Referenz mit
allen Inlets und Outlets steht in `doc/pd-klassen.md`.

- `+` — Addition · Inlets: 0: Wert (heiß) · 1: Summand (kalt)
- `bng` — Bang-Button (UI-Auslöser) · Inlets: 0: beliebige Nachricht → Bang
- `cycle` — Noten-Zyklus: spielt Pitch/Velocity als Schleife · Inlets: 0: Pitch · 1: Velocity
- `direct` — leitete Pulse nach Knotenregeln weiter (Transitionsnetz) · Inlets: 0: Puls
- `drums~` — synthetisches Schlagzeug · Inlets: 0: Trigger · 1: Level
- `f` — speichert einen Wert · Inlets: 0: setzen und ausgeben (heiß) · 1: nur setzen, ohne Ausgabe (kalt)
- `floatatom` — Zahlenfeld (Eingabe/Anzeige) · Inlets: 0: Wert
- `hsl` — Horizontaler Schieberegler (UI) · Inlets: 0: Wert
- `mod` — Modulo (Rest) · Inlets: 0: Wert (heiß) · 1: Teiler (kalt)
- `msg` — Message-Box: sendet ihren Text als Nachricht bei Bang · Inlets: 0: Bang löst Ausgabe aus
- `out~` — Audioausgang des Toolkits (Argument = Volume, intern auf dac~) · Inlets: 0: Audiosignal · 1: Volume
- `r` — Empfänger eines globalen Namens · Inlets: —
- `random` — Zufallszahl 0..N-1 · Inlets: 0: Bang (heiß) · 1: Bereich N (kalt)
- `s` — Sender an globalen Namen · Inlets: 0: Nachricht
- `sel` — vergleicht die Eingabe, feuert den passenden Outlet · Inlets: 0: Wert
- `tempo` — Taktgeber: gibt einen gleichmäßigen Bang-Strom aus (BPM, Taktart) · Inlets: 0: Start/Stopp · 1: BPM (kalt) · 2: Taktart (kalt)
- `tgl` — Toggle-Schalter (UI, 0/1) · Inlets: 0: 0/1

## Objekte

- `tgl 15 0 empty empty empty 17 7 0 10 #fcfcfc #000000 #000000`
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
- `r next`
- `f`
- `+ 1`
- `sel 7`
- `5 0 0 0 - - - 0`
- `direct`
- `36`
- `r k`
- `s k`
- `s s`
- `s h`
- `r s`
- `38`
- `42`
- `r h`
- `tempo 120 0.25`
- `hsl 64 15 0 1 0 1 empty empty Vol -2 -8 0 10 #fcfcfc`
- `out~ 0.1`
- `drums~, f 9`

