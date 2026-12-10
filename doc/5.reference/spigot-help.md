# spigot-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/spigot-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/spigot-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/spigot-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 28 |
| Verbindungen | 5 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

- pass or block messages
control: nonzero to pass messages , zero to stop them, f 28
updated for Pd version 0.38
optional arg sets the initial state (0 by default), f 29
<= click
- pass or block messages
float - nonzero to pass messages , zero to stop them.
anything - any message to pass or not., f 55
1) float - initialize right inlet., f 52
anything - any input message if spigot is opened.
[spigot] passes messages from its left inlet to its outlet , as long as a nonzero number is sent to its right inlet. When its right inlet gets zero , incoming messages are "blocked" i.e. , ignored.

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

msg „0.5 1000“
└─▶ spigot #9  (inlet 0: Nachricht)
    └─▶ print  (inlet 0: beliebige Nachricht)

msg „walk the cat“
└─▶ spigot #9  (inlet 0: Nachricht)

tgl
└─▶ spigot #9  (inlet 1: 0 = blockiert, ungleich 0 = durch (kalt))

bng
└─▶ spigot #9  (inlet 0: Nachricht)
```

## Objekte

- `spigot` ×3
- `0.5 1000`
- `print`
- `walk the cat`
- `tgl 19 0 empty empty empty 0 -6 0 8 #dfdfdf #000000 #000000 0 1`
- `cnv 1 460 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLET: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000`

