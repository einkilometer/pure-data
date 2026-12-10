# namecanvas-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/namecanvas-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/namecanvas-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/namecanvas-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 62 |
| Verbindungen | 7 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 5 |

## Beschreibung

This subpatch has its own name. It can receive messages sent to it from anywhere., f 34
<= but you need to know the name of the canvas (file) in advance., f 32
Note this doesn't make it possible to use "\$0".
A local subpatch , useful in abstractions.
see also:
click:
show/hide window
You can use namecanvas to name subpatches s well.
But this is not necessary as you can also send messages to the subpatch using the subpatch's name (preceded by 'pd-'). Check example above to the right., f 54
Instead of using [namecanvas] , we're sending messages directly to the subpatch. The 'vis' message can be used to show/hide it., f 63
show window
hide window
show/hide window
Note that when you have a patch loaded as an abstraction , besides the 'pd-' prefix , you also need to end with ".pd"! This is used to the right to open the "pd-messages" example , loaded below , which includes more information on 'dynamic patching'., f 40
updated for Pd version 0.52
<= click
1) symbol -
NONE
NONE
sets the canvas name., f 22
- attach a name to a pd window.
You can use [namecanvas] to attach a receive name to a canvas (patch window) so you can send it messages (useful for 'dynamic patching'). Below , we use it to name this canvas 'bonzo' and send it a message that makes it create a message box., f 55
This is needed to send messages to an abstraction's main canvas locally (using "\$0" to give it a local name). But its use in making self-editing patches is dangerous since if you use it to edit the [namecanvas] itself away you can cause Pd to crash. Instead , you can use the file name (preceded by "pd-") to access its main window , see:, f 54
You can give different windows the same name to communicate with them all via a single message. Similarly , any patches or subpatches with the same name receive the same messages.
You can also give multiple names to a single canvas with more than one [namecanvas] , below we now give this window a second local name with "\$0". You can also use "\$0" in the name of subpatches by the way and we also have this example below. Note that in this case you need to use [send] as "\$0" doesn't work in messages. Again , this is useful for abstractions., f 63
open -->
<-- click
<-- click
- attach a name to a pd window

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

msg „msg 320 170 wassup?“
└─▶ s \$0-local-name  (inlet 0: Nachricht)

msg „vis 1“
└─▶ s pd-subpatch  (inlet 0: Nachricht)

msg „vis 0“
└─▶ s pd-subpatch  (inlet 0: Nachricht)

tgl #24
└─▶ msg „vis \$1“ #23  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s pd-\$0-local-subpatch  (inlet 0: Nachricht)

tgl #41
└─▶ msg „vis \$1“ #14  (inlet 0: Bang löst Ausgabe aus)
    └─▶ s pd-pd-messages.pd  (inlet 0: Nachricht)
```

## Objekte

- `namecanvas` ×2
- `namecanvas bonzo`
- `namecanvas banzai`
- `how are 'ya?`
- `s pd-subpatch`
- `namecanvas \$0-local-name`
- `s pd-\$0-local-subpatch`
- `s \$0-local-name`
- `msg 320 170 wassup?`
- `\; banzai msg 100 100 hello`
- `vis \$1` ×2
- `vis 1`
- `vis 0`
- `tgl 19 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000 0 1` ×2
- `pd-messages`
- `s pd-pd-messages.pd`
- `cnv 1 888 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 2 460 2 empty empty ARGUMENT: 8 12 0 13 #202020 #000000 0`
- `cnv 5 460 5 empty empty INLETS: 8 18 0 13 #202020 #000000 0`
- `cnv 5 460 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 2 460 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `\; bonzo msg 285 175 hey there`
- `\; pd-namecanvas-help.pd msg 40 385 this is safer`
- `\; pd-subpatch msg 100 150 how are 'ya?`
- `pdcontrol`

