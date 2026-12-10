# timer-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/timer-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/timer-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/timer-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 51 |
| Verbindungen | 13 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

- measure logical time
see also:
updated for Pd version 0.47
These symbols can also be preceded by "per" (as in "permin" , "permsec" , etc.) In this case , 60 permin means 1/60 min (hence , the same as 'BPM')., f 78
- millisecond (msec for short) ; - seconds (sec) ; - minutes (min) ; - samples (samp) - depends on the sample rate the patch is running, f 67
set tempo units
Here , the metronome outputs at intervals of one beat at 90 beats per minute as the timer also set to that tempo measures., f 29
reset (set elapsed time to zero), f 18
output elapsed time. You can click multiple times since it was last reset., f 25
elapsed time in the specified time units, f 20
Note you need to reset the elapsed time to zero when you change the tempo message when the object is running , otherwise you get funny results because the change takes effect immediately and gets applied to the remaining part of the elapsed time., f 75
bang - reset (set elapsed time to zero).
- measure logical time
tempo <float , symbol> -
set tempo value (float) and time unit symbol., f 24
1) float - tempo value (default 1)., f 42
2) symbol - time unit (default 'msec')., f 43
bang - output elapsed time., f 30
1) float - elapsed time in msec.
click =>
The [timer] object measures elapsed logical time. Logical time moves forward as if all computation were instantaneous and as if all [delay] and [metro] objects were exact. By default , the time unit is 1 millisecond , but you can change this with the 'tempo' message (as in [delay] , [metro] and [text sequence]) , which takes a different tempo number and a time unit symbol. Possible symbols are:, f 82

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

msg „bang“
└─▶ timer #1  (inlet 1: Bang (Stopp))
    └─▶ floatatom #4  (inlet 0: Wert)

tgl
└─▶ t f f  (inlet 0: Wert)
    ├─▶ metro 1 90 permin  (inlet 0: Start/Stopp (ungleich 0 startet))
    │   └─▶ bng #35  (inlet 0: beliebige Nachricht → Bang)
    │       └─▶ timer 90 permin  (inlet 1: Bang (Stopp))
    │           └─▶ floatatom #9  (inlet 0: Wert)
    └─▶ sel 1  (inlet 0: Wert)
        └─▶ bng #34  (inlet 0: beliebige Nachricht → Bang)
            └─▶ timer 90 permin  (inlet 0: Bang (Start))

msg „tempo 1 sec“
└─▶ timer #1  (inlet 0: Bang (Start))

msg „tempo 1 msec“
└─▶ timer #1  (inlet 0: Bang (Start))

bng #33
└─▶ timer #1  (inlet 0: Bang (Start))
```

## Objekte

- `bang`
- `timer` ×3
- `7 0 0 0 - - - 0`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1`
- `delay`
- `sel 1`
- `5 0 0 0 - - - 0`
- `t f f`
- `metro`
- `metro 1 90 permin`
- `timer 90 permin`
- `realtime`
- `cputime`
- `tempo 1 sec`
- `tempo 1 msec`
- `text sequence`
- `cnv 5 450 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 450 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 450 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 1 450 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 450 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 600 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×3

