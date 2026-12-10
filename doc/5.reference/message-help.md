# message-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/message-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/message-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/message-help.pd.txt#L1>

_206 Objekte · 69 Verbindungen · Tiefe 1 · 7 Canvas-Ebene(n)_

## Beschreibung

You can send messages to message boxes to change their content - open the subpatch below for details:, f 41
Messages to change contents of messages boxes:
"set" with no arguments clears it
"set" to set contents (numbers and/or symbols)
"add" to add numbers and/or symbols , plus a terminating semicolon, f 36
"add2" to add contents without the terminating semicolon
add a comma
add a semicolon
add a dollar-sign argument
add a dollar-sign-plus-symbol argument
You can separate multiple messages by commas., f 26
updated for Pd version 0.52
three items list
Click on the messages to store them in the [text] object., f 30
Here's another example. Below we have a list where commas and semicolons are escaped and therefore they are not treated as they normally would. The comma does not separate the message and the semicolon does not define a send address. Note , however , how the backslash needs to be after a space , so you end up with an item followed separately by a comma or a semicolon , otherwise it is treated as part of the element it is attached to., f 66
sets the value of non literal "\$1"
The locality symbol "\$0" can be escaped and used in messages to set the send or receive names of iemGUIS , see the example with the slider below.
The messages below are properly stored in this text object , which is an object that defines and manipulates texts in Pd.
<= click
see result in printout window
The backlash character is used in Pd to escape special characters that are handled differently in Pd. Such characters are: spaces , commas , semicolons , dollar signs (as in the locality syntax) and the backslash character itself. See examples below., f 66
<-- click to open text window
<-- check properties
<-- click
If you are using a message as a 'send' , you need to load the '\$0' in an object , since "\$0" doesn't work in messages., f 49
<-- click -->
'\$0' - the patch ID number used to force locality in Pd - is widely used in send/receive names as well as array names. This is especially useful in abstractions so each copy has local names instead of global., f 49
see also:
a symbol message
a bang message
a float message
You can use "\$1" , "\$2" , etc. to make variable messages in message boxes. The dollar sign numbers correspond to elements of an incoming message (number or symbol) , so "\$1" is the 1st element , \$2 the 2nd and so on., f 72
Dollar signs can be part of a symbol., f 19
You can also repeat variables , use them in any order , etc., f 31
repeat an item
repeat 2nd item
reverse list
Note that a message selector doesn't count as a message element. So the first element in the "list one two" message is "one". And the first (and only) element in the "symbol nice" message is "nice"., f 67
If you want to access the message selector with dollar signs , you have to convert the message to a symbol or list message. This is possible with [symbol] and [list] objects., f 61
<-- list box
<-- symbol box
more on dollar variables:
a message with 'walk' selector, f 15
(number box)
If you separate messages by a semicolon , the following message(s) are sent to destinations specified by the selector. A [receive] object with the corresponding destination name gets the message. A message box can start with a semicolon and nothing comes out of it , it all goes to destinations. The order messages are sent are from left to right and top to bottom.e, f 65
Finally , you can escape special characters with backslashes: " ". click and open the subpatch below for more information., f 42
<= click
NONE
anything -
one or more messages when activated via clicks or when receiving messages., f 46
set <list> - set message., f 60
add <list> - add message terminating by a semicolon., f 60
add2 <list> - add message without the terminating semicolon., f 61
addcomma - add a comma., f 58
addsemi - add a semicolon., f 57
adddollar <float> - add a dollar-sign argument., f 67
adddollsym <symbol> - add a dollar-sign symbol that starts with a float., f 72
anything - any other message activates and send contents., f 61
- a clickable message box.
Message boxes hold one or more messages that get sent to its outlet or to given destinations when the box is activated. Messages in Pd consist of a selector (a symbol) and zero or more arguments. The selectors "float" , "bang" , "symbol" and "list" are common and special selectos in Pd. Numbers and lists that start with numbers are automatically given the 'float' and 'list' selectors , respectively., f 74
Clicking on a message activates it and sends its content , so you can use them for push buttons. Click on the messages while watching the printout window:, f 74
When an object receives a message , it checks for the selector. The [float] object receives a float message to store and output it , but it doesn't work with the selector "doesn't"! A number box also understands a float message and passes it through. What comes out of control objects and number/symbol/list boxes are all just messages as well!, f 74
open subpatch to see how to deal with '\$0' -->, f 24
<-- object (different border)
<-- click
<-- click and drag
- a clickable message box
bang
Symbol
(implicit)
List
(implicit)
float
Special selectors:
Messages with other selectors:, f 16
(just a selector)
selector "turn"
selector "open"
A message selector is the first symbol in a message and defines its data type. The special types are: float , symbol , list , bang and pointer (this one used for data structures only). The "float" selector doesn't need to be specified for number and neither does "list" if its first element is a number. Other message selectors can be anything else. If a message contains only one symbol , like "stop" , it is considered a selector with no actual message attached.
<-- can't have arguments
<-- can have only one argument
Note on numeric precision. floats are represented in messages with the '%g' format and its default precision , check the help file of [makefilename] for details., f 61
Details on selectors and numeric precision:, f 23

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „walk the dog“
└─▶ print #1  (inlet 0: beliebige Nachricht)

receive my-receiver-name
└─▶ floatatom #3  (inlet 0: Wert)
    └─▶ print my-receiver-name  (inlet 0: beliebige Nachricht)

receive another-receiver
└─▶ floatatom #4  (inlet 0: Wert)
    └─▶ print another-receiver  (inlet 0: beliebige Nachricht)

msg „1 , 2 , 3 , 4“
└─▶ print #9  (inlet 0: beliebige Nachricht)

msg „1 , 2 , 3 ; my-receiver-name 100 , 200 ,“
└─▶ print message  (inlet 0: beliebige Nachricht)

msg „bang“
└─▶ print #1  (inlet 0: beliebige Nachricht)

msg „symbol hi“
└─▶ print #1  (inlet 0: beliebige Nachricht)

msg „3“
└─▶ float  (inlet 0: setzen und ausgeben (heiß))
    └─▶ floatatom #25  (inlet 0: Wert)
        └─▶ print #26  (inlet 0: beliebige Nachricht)

msg „; my-receiver-name 858 ; another-receive“
└─▶ print nothing  (inlet 0: beliebige Nachricht)

msg „doesn't work“
└─▶ float  (inlet 0: setzen und ausgeben (heiß))

floatatom [0–127]
```

_(Darstellung gekürzt — der Patch hat mehr als 40 Kanten)_

