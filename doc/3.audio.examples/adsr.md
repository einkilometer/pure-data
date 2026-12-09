# adsr

Pure Data documentation (doc) / 3.audio.examples · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/adsr.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/adsr.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/3.audio.examples/adsr.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 56 |
| Verbindungen | 29 |
| Verschachtelungstiefe | 0 |
| Canvas-Ebenen | 1 |

## Beschreibung

trigger
on release ramp
back to zero
ADSR ENVELOPE
attack
decay
sustain
release
attack
ATTACK:
test for negative trigger
if so , zero
the output
in any case
... do this
Negative triggers cause the output to jump to zero and then attack (instead of attacking from the current location)., f 50
Arguments: level , attack time , decay time , sustain level , release time. A , D , and R are in msec and S is in percent. This patch is used as an abstraction in various examples.
multiply by peak level and pack with decay time, f 24
on attack , set a delay for sustain, f 17
recall sustain value convert from percent, f 20
optionally bash to zero, f 12
generate envelope
send to [line~]
send to [line~]
get attack , decay and release lines, f 18
When you send this patch a positive trigger it schedules a [line~] to do an attack and decay , and if zero , it starts the release ramp., f 50
Objects such as [f] and [pack] can be given dollar sign arguments to initialize their contents from [adsr]'s creation arguments. Inlets are supplied to change them on the fly., f 50
if zero , release and cancel decay, f 10
then recall peak level and pack with attack time and send to [line~], f 24
peak level, f 5

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

inlet #0
└─▶ sel 0  (inlet 0: Wert)
    ├─▶ msg „stop“  (inlet 0: Bang löst Ausgabe aus)
    │   └─▶ del \$2  (inlet 0: Wert)
    │       └─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))
    │           └─▶ * 0.01  (inlet 0: Wert (heiß))
    │               └─▶ * \$1  (inlet 0: Wert (heiß))
    │                   └─▶ pack f \$3  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │                       └─▶ s \$0-line #46  (inlet 0: Nachricht)
    ├─▶ pack 0 \$5  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
    │   └─▶ s \$0-line #45  (inlet 0: Nachricht)
    └─▶ moses  (inlet 0: Wert)
        ├─▶ t b b  (inlet 0: Wert)
        │   ├─▶ b  (inlet 0: beliebige Nachricht → Bang)
        │   │   ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))
        │   │   │   └─▶ pack f \$2  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))
        │   │   │       └─▶ s \$0-line #49  (inlet 0: Nachricht)
        │   │   └─▶ del \$2  (inlet 0: Wert)
        │   │       └─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))  … bereits oben
        │   └─▶ msg „0“  (inlet 0: Bang löst Ausgabe aus)
        │       └─▶ s \$0-line #49  (inlet 0: Nachricht)
        └─▶ b  (inlet 0: beliebige Nachricht → Bang)
            ├─▶ f \$1  (inlet 0: setzen und ausgeben (heiß))  … bereits oben
            └─▶ del \$2  (inlet 0: Wert)  … bereits oben

inlet #1
├─▶ f \$1  (inlet 1: nur setzen, ohne Ausgabe (kalt))
│   └─▶ pack f \$2  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben
└─▶ * \$1  (inlet 1: Faktor (kalt))
    └─▶ pack f \$3  (inlet 0: Wert 1 (heiß, löst Ausgabe aus))  … bereits oben

inlet #5
├─▶ del \$2  (inlet 1: Verzögerung in ms)
│   └─▶ f \$4  (inlet 0: setzen und ausgeben (heiß))  … bereits oben
└─▶ pack f \$2  (inlet 1: Wert 2 (kalt))
    └─▶ s \$0-line #49  (inlet 0: Nachricht)  … bereits oben

inlet #9
└─▶ pack f \$3  (inlet 1: Wert 2 (kalt))
    └─▶ s \$0-line #46  (inlet 0: Nachricht)  … bereits oben

inlet #10
└─▶ f \$4  (inlet 1: nur setzen, ohne Ausgabe (kalt))
    └─▶ * 0.01  (inlet 0: Wert (heiß))  … bereits oben

inlet #11
└─▶ pack 0 \$5  (inlet 1: Wert 2 (kalt))
    └─▶ s \$0-line #45  (inlet 0: Nachricht)  … bereits oben

r \$0-line
└─▶ line~  (inlet 0: Zielwert)
    └─▶ outlet~  (inlet 0: Audiosignal)
```

## Objekte

- `inlet` ×6
- `sel 0`
- `f \$1`
- `del \$2`
- `line~`
- `f \$4`
- `stop`
- `pack 0 \$5`
- `* \$1`
- `outlet~`
- `* 0.01`
- `moses`
- `t b b`
- `0`
- `b`
- `pack f \$2`
- `pack f \$3`
- `s \$0-line` ×3
- `r \$0-line`

