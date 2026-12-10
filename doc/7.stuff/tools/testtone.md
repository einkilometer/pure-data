# testtone

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**Autor/Lizenz:** Miller Puckette and others (BSD) · **Repository:** <https://github.com/pure-data/pure-data>

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/testtone.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/testtone.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/testtone.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 523 |
| Verbindungen | 372 |
| Verschachtelungstiefe | 3 |
| Canvas-Ebenen | 19 |

## Beschreibung

NONE
ALL
Noise
01-08
Channel assign:, f 7
In
Out
Pitch
MIDI
Hertz
|
|
|
|
|
|
---
see if Pd's time
measurement works:
print out literal values from ADC 1
optionally multiply by 1000
get current sample rate
This window has various weird debugging stuff...
---- AUDIO OUTPUT ON/OFF ----
|
|
|
|
|
|
|
|
|
|
|
|
note on
control in
rate
vel
length
Generate random note out messages, f 9
ON/OFF
value
channel
control #
control out messages -->
Welcome to Pd ("Pure Data"). Pd is Free software under the BSD license (see LICENSE.txt in the distribution for details). For help , please go to the "Help" menu., f 74
1
2
3
4
5
6
7
8
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
|
A toggle sets a highpass filter for the input channels with a cuttof frequency of 5Hz. This is useful to filter DC offsets., f 61
Audio output:
Channel assignment:
You can click on the bigger number box below them to send the input channels to the output channels and monitor the input sound. The gain level is set in dB within the 0-120 range (over 100 you're adding up to 20dB in gain), f 61
For this to work , you need to set your input and output MIDI device(s) in Pd->Preferences->MIDI. Once you have it ready , check the objects below to the left for incoming MIDI messages., f 50
Output Monitor:
In this patch we have 8 input and 8 output audio channels that depend on your audio settings. In order to set them , go to Pd->Preferences->Audio , where you can choose audio input and output devices plus the number of input and output channels (by default , Pd loads only 2 input/output channels)., f 61
The default test sound is a pure tone (a sine wave) , you can change its pitch either in MIDI or Hertz (default is MIDI pitch 69 / 440 Hz). You can also change the test sound to white noite with the radio button., f 61
Input Monitor:
There are toggles for each channel that you can set on/off. The "ALL" bang button turns all output channels on (default) and the "NONE" button sets them all off. This affects both the OUTPUT MONITOR (if you set the test gain dB) as well as the INPUT MONITOR (if you set the input monitor gain)., f 51
MIDI Input/Output:
You can use radio buttons to the right to reassing input and output channels into different groups. By default input and output channels are assigned from 1 to 8 , but you can test other groups of 8 channels (up to the range from 57 to 64). Hence , you can test up to 64 input or output channels!, f 50
To the top left you can test the output with a test sound by adjusting the "test gain" level in dB. Do this by setting a value from 0-100 in the number box or by setting preset levels in the radio button below: 80 dB , 60 dB of Off (0 dB). A VU meter display the output level of the test sound., f 61
The VU meters show us the audio input level of each input channel , with number boxes below showing us the RMS dB level in the range from 0 to 100 dB as given by the [env~] object., f 61
For testing MIDI output , there's a subpatch that generates random MIDI-Note messages. Open it up to check it out. There's also an object that sends MICI CC messages., f 50
<-- Input monitor gain (0-120 dB), f 17
<-- Input highpass, f 9
(raw)
TEST GAIN (dB)
80
60
Off
09-16
17-24
25-32
33-40
41-48
49-56
57-64
0-100
--- OUTPUT MONITOR ---
|
|
----------------- INPUT MONITOR -----------------
Pure Tone
TEST SOUND
This window is used to test audio and MIDI connections. You can go to "Preferences -> Edit Preferences" to configure "Audio" and "MIDI" settings to choose your Input/output devices. For more details on how this patch works , see [pd instructions]. Check also the Pd Manual chapter 3 for info on Audio and MIDI Settings and configuration., f 74
port
ch
-------------- MIDI INPUT MONITOR --------------
-------------- MIDI OUTPUT TEST --------------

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

notein
├─▶ stripnote  (inlet 0: Note)
│   ├─▶ floatatom #3  (inlet 0: Wert)
│   │   └─▶ bng #24  (inlet 0: beliebige Nachricht → Bang)
│   └─▶ floatatom #0  (inlet 0: Wert)
├─▶ stripnote  (inlet 1: Velocity)
└─▶ floatatom #154  (inlet 0: Wert)

ctlin
├─▶ floatatom #5  (inlet 0: Wert)
│   └─▶ bng #25  (inlet 0: beliebige Nachricht → Bang)
├─▶ floatatom #4  (inlet 0: Wert)
└─▶ floatatom #157  (inlet 0: Wert)

tgl
└─▶ Unterpatch #72  (inlet 0: je nach Inhalt)

midiin
├─▶ floatatom #71  (inlet 0: Wert)
└─▶ floatatom #155  (inlet 0: Wert)

floatatom [0–127] #78
└─▶ ctlout  (inlet 1: Controller)

floatatom [0–127] #79
└─▶ ctlout  (inlet 0: Wert)

floatatom [1–64]
└─▶ ctlout  (inlet 2: Kanal)
```

## Objekte

- `5 0 0 0 - - - 0` ×3
- `notein`
- `stripnote`
- `4 0 0 0 - - - 0` ×6
- `3 0 0 0 - - - 0` ×5
- `ctlin`
- `tgl 20 0 \$0-tone-ch1 \$0-tone-ch1 1 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `tgl 20 0 \$0-tone-ch2 \$0-tone-ch2 2 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `tgl 20 0 empty empty empty 20 8 0 8 #dfdfdf #000000 #000000 0 1`
- `tgl 22 0 \$0-tone-hipass \$0-tone-hipass-set empty 23 8 0 12 #dfdfdf #000000 #000000 0 1`
- `tgl 20 0 \$0-tone-ch3 \$0-tone-ch3 3 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `tgl 20 0 \$0-tone-ch4 \$0-tone-ch4 4 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `tgl 20 0 \$0-tone-ch5 \$0-tone-ch5 5 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `tgl 20 0 \$0-tone-ch6 \$0-tone-ch6 6 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `bng 19 250 50 0 \$0-tone-all \$0-tone-all empty 21 9 0 12 #dfdfdf #000000 #000000`
- `bng 19 250 50 0 \$0-tone-none \$0-tone-none empty 21 9 0 12 #dfdfdf #000000 #000000`
- `vradio 19 1 0 2 \$0-tone-type \$0-tone-type-set empty 0 -6 0 8 #dfdfdf #000000 #000000 0`
- `vradio 19 1 0 3 \$0-tone-radio \$0-tone-radio-set empty 0 -6 0 8 #dfdfdf #000000 #000000 0`
- `tgl 20 0 \$0-tone-ch7 \$0-tone-ch7 7 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `tgl 20 0 \$0-tone-ch8 \$0-tone-ch8 8 5 30 0 12 #dfdfdf #000000 #000000 0 1`
- `4 0 100 1 - \$0-tone-level-set \$0-tone-level 16`
- `5 0 136 1 - \$0-tone-pitch-set \$0-tone-pitch 0`
- `6 0 20000 1 - \$0-tone-hz-set \$0-tone-hz 0`
- `bng 20 250 50 0 empty empty empty 17 7 0 10 #dfdfdf #000000 #000000` ×2
- `vradio 19 1 0 8 \$0-inch-sel \$0-inch-sel empty 0 -8 0 10 #dfdfdf #000000 #000000 0`
- `vradio 19 1 0 8 \$0-outch-sel \$0-outch-sel empty 0 -8 0 10 #dfdfdf #000000 #000000 0`
- `4 0 120 0 - \$0-input-monitor-gain-set \$0-input-monitor-gain 16`
- `vu 19 120 \$0-vu1 empty -1 -10 0 12 #404040 #000000 0 0`
- `vu 19 120 \$0-vu2 empty -1 -10 0 10 #404040 #000000 1 0`
- `vu 19 120 \$0-vu3 empty -1 -10 0 12 #404040 #000000 0 0`
- `vu 19 120 \$0-vu4 empty -1 -10 0 10 #404040 #000000 1 0`
- `vu 19 120 \$0-vu5 empty -1 -10 0 12 #404040 #000000 0 0`
- `vu 19 120 \$0-vu6 empty -1 -10 0 10 #404040 #000000 1 0`
- `vu 19 120 \$0-vu7 empty -1 -10 0 12 #404040 #000000 0 0`
- `vu 19 120 \$0-vu8 empty -1 -10 0 10 #404040 #000000 1 0`
- `osc~`
- `mtof`
- `6 0 0 0 - - - 0` ×2
- `r \$0-tone-pitch`
- `noise~`
- `+~` ×9
- `- 1`
- `* -1`
- `line~` ×12
- `*~` ×19
- `\$1 20` ×2
- `0 0 0 0 - - - 0`
- `dbtorms` ×2
- `s~ \$0-tone-osc`
- `r \$0-tone-radio`
- `0`
- `80`
- `60`
- `r \$0-tone-type`
- `r \$0-tone-level`
- `s \$0-tone-level-set`
- `set \$1` ×12
- `s \$0-tone-pitch-set`
- `r \$0-tone-hz`
- `s \$0-tone-hz-set`
- `ftom`
- `select 0 1 2, f 15`
- `pack f 50` ×2
- `abs~` ×9
- `snapshot~` ×9
- `rmstodb` ×9
- `inlet~` ×9
- `- 100` ×18
- `t f b` ×9
- `slop~ 0 0 2 0 1e+09` ×9
- `pack` ×9
- `env~ 2048 512` ×9
- `s \$0-test-vu`
- `clip 0 100`
- `sel 0 1 2 3 4 5 6 7` ×2
- `s \$0-inchlist`
- `r \$0-inch-sel`
- `set 1 2 3 4 5 6 7 8` ×2
- `set 9 10 11 12 13 14 15 16` ×2
- `set 17 18 19 20 21 22 23 24` ×2

_… 89 weitere Objekt-Typen (siehe .pd.txt)_

