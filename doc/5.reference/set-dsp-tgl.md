# set-dsp-tgl

Pure Data documentation (doc) / 5.reference · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-dsp-tgl.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-dsp-tgl.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/set-dsp-tgl.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 16 |
| Verbindungen | 9 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

This is a simple helper abstraction for the Pd docs that sets the toggle according to the DSP state., f 42
The trick is to rely on these messages sent by Pd. For more details on these and other messages that Pd sends or receives , click here --->, f 39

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

r \$0-tgl
└─▶ outlet  (inlet 0: Wert)

receive pd-dsp-started
└─▶ msg „set 1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s \$0-set-tgl  (inlet 0: Nachricht)

receive pd-dsp-stopped
└─▶ msg „set 0“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s \$0-set-tgl  (inlet 0: Nachricht)

bng
└─▶ Unterpatch  (inlet 0: je nach Inhalt)
```

## Objekte

- `set 0`
- `set 1`
- `s \$0-set-tgl`
- `r \$0-tgl`
- `outlet`
- `tgl 20 0 \$0-tgl \$0-set-tgl empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1`
- `inlet`
- `pdcontrol`
- `dir`
- `\; pd open pd-messages.pd \$1`
- `receive pd-dsp-started`
- `receive pd-dsp-stopped`
- `bng 21 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000`

