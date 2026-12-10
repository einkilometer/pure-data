# osc-voice

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/osc-voice.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/osc-voice.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/osc-voice.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 41 |
| Verbindungen | 34 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

amplitude
pitch
The amplitude and pitch are controlled by quartic envelopes as in the previous example. Here we introduce two new features. First , there are number boxes to show the most recent targets for amplitude and frequency , which you can also use to change the values. Also , if amplitude gets a message without an explicit time value , we supply a default of "30"., f 63
see or
change
and
first bang the "30" , then pass the list on, f 22
This abstraction is used in patch D13.additive.qlist.pd.
This is more CPU efficient than a message., f 17
Other small differences from the previous patch: pitch and amplitude are now in MIDI and dB., f 55
The [pack] always gets a 30 , but if you send a pair of numbers to amplitude , the second one overrides the 30, f 28
amp ->
pitch ->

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

r amp\$1
└─▶ t l b, f 8  (inlet 0: Wert)
    ├─▶ unpack f f  (inlet 0: Liste)
    │   ├─▶ dbtorms  (inlet 0: dB)
    │   │   └─▶ sqrt #9  (inlet 0: Wert (heiß))
    │   │       └─▶ sqrt #10  (inlet 0: Wert (heiß))
    │   │           └─▶ pack  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   │               └─▶ line~ #1  (inlet 0: Zielwert)
    │   │                   ├─▶ *~ #15  (inlet 0: Signal)
    │   │                   └─▶ *~ #15  (inlet 1: Faktor)
    │   ├─▶ msg „set \$1“ #19  (inlet 0: Bang löst Ausgabe aus)
    │   │   └─▶ floatatom #18  (inlet 0: Wert)
    │   │       └─▶ s amp\$1  (inlet 0: Nachricht)
    │   └─▶ pack  (inlet 1: Wert 2 (kalt))
    └─▶ f 30  (inlet 0: setzen und ausgeben (heiß))
        └─▶ pack  (inlet 1: Wert 2 (kalt))

r pit\$1
└─▶ unpack  (inlet 0: Liste)
    ├─▶ mtof  (inlet 0: MIDI-Note)
    │   └─▶ sqrt #11  (inlet 0: Wert (heiß))
    │       └─▶ sqrt #12  (inlet 0: Wert (heiß))
    │           └─▶ line~ #0  (inlet 0: Zielwert)
    │               ├─▶ *~ #13  (inlet 0: Signal)
    │               │   ├─▶ *~ #14  (inlet 0: Signal)
    │               │   │   └─▶ osc~  (inlet 0: Frequenz)
    │               │   └─▶ *~ #14  (inlet 1: Faktor)
    │               └─▶ *~ #13  (inlet 1: Faktor)
    ├─▶ msg „set \$1“ #21  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ floatatom #20  (inlet 0: Wert)
    │       └─▶ s pit\$1  (inlet 0: Nachricht)
    └─▶ line~ #0  (inlet 1: Dauer in ms)
```

## Objekte

- `line~` ×2
- `*~` ×5
- `dbtorms`
- `t l b, f 8`
- `pack`
- `unpack`
- `osc~`
- `mtof`
- `sqrt` ×4
- `outlet~`
- `5 0 0 0 - - - 0` ×2
- `set \$1` ×2
- `unpack f f`
- `f 30`
- `r amp\$1`
- `s amp\$1`
- `s pit\$1`
- `r pit\$1`

