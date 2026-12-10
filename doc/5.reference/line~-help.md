# line~-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line~-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line~-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line~-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 45 |
| Verbindungen | 12 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

see also:
- audio ramp generator
updated for Pd version 0.33
a single number jumps to value immediately if no value is priorly sent to the right outlet, f 45
right inlet sets next ramp time (cleared when ramp starts!), f 31
a pair of numbers starts a ramp (first value: destination , second: ramp time), f 38
<= click
float - set target value and start ramp.
stop - stop the ramp.
float - set next ramp time (cleared when ramp starts).
- audio ramp generator
signal - ramp values.
NONE
setting start , target and duration with two messages., f 28
DSP on/off
The [line~] object generates linear ramps whose levels and timing are determined by messages you send it. Note that the right inlet value (for ramp time in milliseconds) is cleared when the object receives a value in the left inlet (unlike other objects in Pd). Thus , if you don't reset a time in the right inlet before sending [line~] a float , it jumps immediately to the target value. You can also use a list of two floats to distribute the values over the inlets (as usual in Pd) , which keeps resetting the time ramp., f 85
"stop" message freezes [line~] at its current value
Note that the [line~] is always bound to audio block boundaries. This means it always starts a ramp in the beginning of an audio block and finishes it at the end of an audio block as well. If you want better precision with ramps that are shorter than an audio block or ramps that start and stop in the middle of an audio blocks you can use [vline~] , which also has a delay parameter to schedule different ramps., f 85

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

msg „1 1000“
└─▶ line~ #2  (inlet 0: Zielwert)
    └─▶ snapshot~  (inlet 0: Signal)
        └─▶ floatatom #3  (inlet 0: Wert)

msg „2“
└─▶ line~ #2  (inlet 0: Zielwert)

msg „stop“
└─▶ line~ #2  (inlet 0: Zielwert)

msg „0“
└─▶ line~ #2  (inlet 0: Zielwert)

floatatom #13
└─▶ line~ #2  (inlet 1: Dauer in ms)

msg „0 5000“
└─▶ line~ #2  (inlet 0: Zielwert)

loadbang
└─▶ metro 100  (inlet 0: Start/Stopp (ungleich 0 startet))
    └─▶ snapshot~  (inlet 0: Signal)

msg „0 , 1 1000“
└─▶ line~ #2  (inlet 0: Zielwert)

set-dsp-tgl
└─▶ msg „; pd dsp \$1“  (inlet 0: Bang löst Ausgabe aus)
```

## Objekte

- `snapshot~`
- `line~` ×3
- `8 0 0 0 - - - 0`
- `1 1000`
- `2`
- `stop`
- `0`
- `line`
- `vline~`
- `5 0 0 0 - - - 0`
- `0 5000`
- `metro 100`
- `loadbang`
- `\; pd dsp \$1`
- `cnv 1 650 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `0 \, 1 1000`
- `set-dsp-tgl`

