# line-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/line-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 50 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

see also:
"stop" message to stop output
creation arguments:
1 initial value
2 time grain in milliseconds (20 by default)
COMPATIBILITY NOTE: in Pd versions before 0.48 , a stop message followed by a new ramp message would incorrectly ramp from the previous start. It now ramps from wherever in the previous segment the object was stopped at. To get the old behavior , set "compatibility" to 0.47 or below in Pd's command line or by a message:, f 74
updated for Pd version 0.48
middle inlet sets next ramp time (cleared when ramp starts!)
right inlet sets grain (not cleared , acts as normal inlet)
"set" to set initial ramp value (without output)
a pair sets target and ramp time
float jumps to value , list sets target , time and grain
A float jumps to the value if no ramp time is set via the middle inlet, f 37
<= click
float - ramp values.
float - set target value and start ramp.
stop - stop the ramp.
set <float> - set initial ramp value.
float - set next ramp time (cleared when ramp starts).
float - sets time grain in ms.
1) float - initial ramp value (default 0).
2) float - time grain in ms (default 20 ms).
- timed ramp generator.
The [line] object takes values for target/time/grain and ramps to the given target over the specified time in milliseconds , updating its output at the "grain rate" (also in milliseconds). A list up to 3 floats distributes the values to the inlets , as usual in Pd. Note that the middle inlet (that sets the time) does not set values for the next ramp (unlike every other inlet in Pd) - thus , sending a float to the left inlet without priorly setting a value in the middle inlet causes a jump in the output regardless of whatever time value was specified in some previous message. On the other hand , setting a grain value persists. A grain value of 0 or less becomes 20 (the default value). If [line] gest a message specifying some new target before reaching the previous one , it takes off from its current value., f 75
- timed ramp generator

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

msg „39“
└─▶ line 0 100  (inlet 0: Zielwert)
    └─▶ floatatom #0  (inlet 0: Wert)

msg „stop“
└─▶ line 0 100  (inlet 0: Zielwert)

msg „set 5“
└─▶ line 0 100  (inlet 0: Zielwert)

floatatom [1–100]
└─▶ line 0 100  (inlet 2: Startwert)

floatatom #13
└─▶ line 0 100  (inlet 1: Dauer in ms)

tgl
└─▶ msg „\$1 1000“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ line 0 100  (inlet 0: Zielwert)

msg „0 , 1 1000 100“
└─▶ line 0 100  (inlet 0: Zielwert)
```

## Objekte

- `8 0 0 0 - - - 0`
- `39`
- `line` ×2
- `line~`
- `stop`
- `line 0 100`
- `set 5`
- `vline~`
- `5 1 100 0 - - - 0`
- `5 0 0 0 - - - 0`
- `\; pd compatibility 0.47`
- `\$1 1000`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `0 \, 1 1000 100`
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 550 1 empty empty 3rd: 8 12 0 13 #9f9f9f #000000 0`

