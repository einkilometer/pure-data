# sizingtest

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/sizingtest.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/sizingtest.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/sizingtest.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 53 |
| Verbindungen | 27 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 3 |

## Beschreibung

This is a very long comment which should wrap right
layout and object sizing test patch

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

floatatom #6
└─▶ vsl 15 128 0 127 0 0 empty empty vslider 17 2 0 10 #fcc4c4
#00fc04 #000000 0 0  (inlet 0: Wert)
    └─▶ floatatom #5  (inlet 0: Wert)

floatatom #7
└─▶ hsl  (inlet 0: Wert)
    └─▶ floatatom #3  (inlet 0: Wert)

floatatom #10
└─▶ osc~  (inlet 0: Frequenz)
    └─▶ dac~ 1  (inlet 0: linkes Signal)

floatatom #23
└─▶ tgl „toggle“  (inlet 0: 0/1)
    └─▶ floatatom #22  (inlet 0: Wert)

tgl
└─▶ route 1 2 3 4  (inlet 0: Liste)
    ├─▶ bng #12  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ bng #13  (inlet 0: beliebige Nachricht → Bang)
    ├─▶ bng #14  (inlet 0: beliebige Nachricht → Bang)
    └─▶ bng #15  (inlet 0: beliebige Nachricht → Bang)

floatatom #27
└─▶ nbx „-1e+37“ #26  (inlet 0: Wert)
    └─▶ floatatom #28  (inlet 0: Wert)

floatatom #31
└─▶ hradio 15 1 0 8 empty empty hradio 8 -8 0 10 #fcfcc4
#0c4044 #000000 0  (inlet 0: Wert)
    └─▶ floatatom #32  (inlet 0: Wert)

floatatom #33
└─▶ vradio „vradio“  (inlet 0: Wert)
    └─▶ floatatom #34  (inlet 0: Wert)

floatatom #37
└─▶ vu 20 160 empty vu_meter -1 -10 0 12 #b8b8b8 #0c4410
1 0  (inlet 0: Pegel)
    ├─▶ floatatom #40  (inlet 0: Wert)
    └─▶ floatatom #39  (inlet 0: Wert)

floatatom #38
└─▶ vu 20 160 empty vu_meter -1 -10 0 12 #b8b8b8 #0c4410
1 0  (inlet 1)

msg „bang“
└─▶ bng „bang“  (inlet 0: beliebige Nachricht → Bang)
    └─▶ floatatom #21  (inlet 0: Wert)
```

## Objekte

- `10 0 0 0 - - - 0` ×2
- `osc~`
- `hsl 128 15 0 127 0 0 empty empty hslider 2 -8 0 10 #c4fcc4`
- `5 0 0 0 - - - 0` ×19
- `vsl 15 128 0 127 0 0 empty empty vslider 17 2 0 10 #fcc4c4`
- `\; this is a tall \; message box \; with \; many \; items`
- `route 1 2 3 4`
- `bng 15 250 50 0 empty empty empty 17 7 0 10 #fcfcfc #000000` ×4
- `hello`
- `cnv 15 100 60 empty empty cnv 0 5 0 14 #e0e0e0 #404040`
- `cnv 15 50 30 empty empty cnv 12 15 0 14 #fc8000 #404040`
- `bng 30 250 50 0 empty empty bang 32 15 0 10 #c4c4fc`
- `1 0 0 0 - - - 0`
- `tgl 30 0 empty empty toggle 32 15 0 10 #e0c4fc #fc0400`
- `tgl 15 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`
- `nbx 5 18 -1e+37 1e+37 0 0 empty empty number 8 -8 0`
- `nbx 5 14 -1e+37 1e+37 0 0 empty empty empty 0 -8 0 10`
- `hradio 15 1 0 8 empty empty hradio 8 -8 0 10 #fcfcc4`
- `vradio 15 1 0 8 empty empty vradio 8 -8 0 10 #fce0c4`
- `vu 20 160 empty vu_meter -1 -10 0 12 #b8b8b8 #0c4410`
- `bang`
- `bng 18 250 50 0 empty empty empty 17 7 0 10 #fcfcfc`
- `loadbang`
- `set foobar`
- `pointer`
- `dac~ 1`

