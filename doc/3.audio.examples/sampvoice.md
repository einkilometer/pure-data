# sampvoice

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/sampvoice.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 49 |
| Verbindungen | 59 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

This is an abstraction used by the polyphonic sampler., f 27
ARGUMENTS FOR NOTES:
pitch in halftones
amplitude (dB)
sample number
duration (msec)
start location (msec)
rise time (msec)
decay time (msec)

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

inlet
└─▶ unpack f f f f f f f  (inlet 0: Liste)
    ├─▶ f #17  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    │   └─▶ mtof  (inlet 0: MIDI-Note)
    │       └─▶ / 261.62  (inlet 0: Wert (heiß))
    │           └─▶ * 4.8e+08  (inlet 0: Wert (heiß))
    │               └─▶ +  (inlet 0: Wert (heiß))
    │                   └─▶ pack f f f f f  (inlet 3)
    │                       ├─▶ msg „1 5“  (inlet 0: Bang löst Ausgabe aus)
    │                       ├─▶ msg „0 , \$1 \$2“  (inlet 0: Bang löst Ausgabe aus)
    │                       ├─▶ msg „\$3 , \$4 1e+07“  (inlet 0: Bang löst Ausgabe aus)
    │                       └─▶ msg „\$5“  (inlet 0: Bang löst Ausgabe aus)
    ├─▶ bng  (inlet 0: beliebige Nachricht → Bang)
    │   ├─▶ delay 5  (inlet 0: Bang)
    │   │   └─▶ t b b b  (inlet 0: Wert)
    │   │       ├─▶ f #16  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ pack f f f f f  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   │       ├─▶ f #17  (inlet 0: setzen und ausgeben (heiß))
    │   │       ├─▶ f #13  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ pack f f f f f  (inlet 1: Wert 2 (kalt))
    │   │       ├─▶ f #14  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ * 48  (inlet 0: Wert (heiß))
    │   │       │       └─▶ + 1  (inlet 0: Wert (heiß))
    │   │       │           ├─▶ +  (inlet 1: Summand (kalt))
    │   │       │           └─▶ pack f f f f f  (inlet 2: Wert 3 (kalt))
    │   │       ├─▶ f #15  (inlet 0: setzen und ausgeben (heiß))
    │   │       │   └─▶ pack f f f f f  (inlet 4)
    │   │       └─▶ del  (inlet 0: Wert)
    │   │           └─▶ f #12  (inlet 0: setzen und ausgeben (heiß))
    │   │               └─▶ msg „0 \$1“  (inlet 0: Bang löst Ausgabe aus)
    │   │                   └─▶ unpack  (inlet 0: Liste)
    │   └─▶ msg „0 5“  (inlet 0: Bang löst Ausgabe aus)
    │       └─▶ vline~ #40  (inlet 0: Zielwert, Dauer, Verzögerung als Liste)
    │           └─▶ *~ #0  (inlet 1: Faktor)
    │               └─▶ *~ #8  (inlet 0: Signal)
    │                   └─▶ outlet~  (inlet 0: Audiosignal)
    ├─▶ f #16  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ del  (inlet 1: Verzögerung in ms)
    ├─▶ f #15  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ f #14  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    ├─▶ f #13  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ f #12  (inlet 1: nur setzen, ohne Ausgabe (kalt))
```

## Objekte

- `*~` ×4
- `outlet~`
- `makefilename sample%d`
- `set \$1`
- `dbtorms`
- `unpack`
- `sqrt` ×2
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
- `vline~` ×3
- `unpack f f f f f f f`
- `pack f f f f f`
- `del`
- `tabread4~`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`
- `* 48`
- `* 4.8e+08`

