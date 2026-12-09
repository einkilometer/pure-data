# qlist-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/qlist-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/qlist-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/qlist-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 72 |
| Verbindungen | 16 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 2 |

## Beschreibung

To run it manually , send "rewind" followed by "next". All messages not preceded by numbers are sent. As soon as a message starting with one or more numbers is encountered , the numbers are output as a list. There are many ways you could design a sequencer around this., f 56
sequence automatically
set relative tempo
go to beginning (and stop)
single-step forward
read a file
write one
This outlet gets a list of leading numbers for the next message , for you to use in designing your own sequencer.
see also:
empty the qlist
add a message to a qlist
add a message to a qlist but don't terminate it
This outlet gets a bang when you hit the end of the sequence. In the file "qlist.txt" the end is delayed 1000 milliseconds after the last message., f 49
These receives are invoked in the file "qlist.txt" in this directory., f 35
- text-based sequencer
single-step forward SUPPRESSING MESSAGE-SENDING
print contents to Pd window
- text-based sequencer
bang - start sequence automatically., f 61
tempo <float> - set relative tempo., f 70
rewind - go to beginning (and stop)., f 63
next <float> -
print - print contents to Pd window., f 62
clear - empty the qlist., f 62
add <anything> - add a message to a qlist., f 71
add2 <anything> - add a message to a qlist but don't terminate it., f 72
read <symbol> - read a file into qlist., f 70
write <symbol> - write contents to a file., f 71
list - list of leading numbers for the next message.
bang - when reaching the end of sequence.
NONE
single-step forward , optional float suppresses message sending.
<= click
click to see its contents and edit it , just like a "text define" object., f 38
Updated for Pd version 0.35
<--
The [qlist] object reads text files containing time-tagged Pd messages. You can have them sequenced automatically (by sending a "bang" message , possibly changing speed via "tempo" messages) or manually via the "rewind" and "next" messages.
To run the qlist automatically , send it a "read" message (the filename is relative to the directory the patch is in) and later a "bang." Messages in the file are separated by semicolons. Optional leading numbers are delay times in milliseconds. If the tempo is different from 1 the messages are sent faster or slower accordingly. Messages should start with a symbol giving the destination object. In the file "qlist.txt" used here , the messages go to objects "this" and "that" which are receives below., f 56
You can also record textual messages and save them to a file. Send "clear" to empty the [qlist] and "add" to add messages (terminated with semicolons.) The message , "add2" adds a list of atoms without finishing with a semicolon in case you want to make variable-length messages., f 56
<-- newer and better replacement for [qlist]

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „rewind“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)
        └─▶ print done  (inlet 0: beliebige Nachricht)

msg „next“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „tempo 1“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „read qlist.txt“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „write /tmp/qlist.txt“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „clear“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „add 500 this is another message“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „add2 that“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „next 1“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

msg „print“
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben

r this
└─▶ print this  (inlet 0: beliebige Nachricht)

r that
└─▶ print that  (inlet 0: beliebige Nachricht)

bng #45
└─▶ qlist #0  (inlet 0: Bang/Tempo)
    ├─▶ floatatom  (inlet 0: Wert)  … bereits oben
    └─▶ bng #32  (inlet 0: beliebige Nachricht → Bang)  … bereits oben
```

## Objekte

- `qlist` ×3
- `rewind`
- `next`
- `5 0 0 0 - - - 0`
- `print done`
- `tempo 1`
- `read qlist.txt`
- `write /tmp/qlist.txt`
- `textfile`
- `clear`
- `add 500 this is another message`
- `add2 that`
- `next 1`
- `print`
- `bng 19 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `text sequence`
- `r this`
- `r that`
- `print that`
- `print this`
- `cnv 1 975 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 550 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 550 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 550 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 550 1 empty empty 2nd: 8 12 0 13 #7c7c7c #000000 0`
- `cnv 1 550 1 empty empty 1st: 8 12 0 13 #7c7c7c #000000 0`

