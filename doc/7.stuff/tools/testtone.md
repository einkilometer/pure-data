# testtone

Pure Data documentation (doc) / 7.stuff/tools · `External / Abstraktion`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/testtone.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/testtone.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/7.stuff/tools/testtone.pd.txt#L1>

_523 Objekte · 372 Verbindungen · Tiefe 3 · 19 Canvas-Ebene(n)_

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

