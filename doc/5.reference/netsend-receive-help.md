# netsend-receive-help

Pure Data documentation (doc) / 5.reference · `Help-Patch`

**PDF:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/netsend-receive-help.pdf#L1>
**Patch:** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/netsend-receive-help.pd#L1>
**Rohtext (txt):** <https://github.com/einkilometer/pure-data/tree/main/doc/5.reference/netsend-receive-help.pd.txt#L1>

## Kennzahlen

| Kennzahl | Wert |
|---|---|
| Objekte | 205 |
| Verbindungen | 70 |
| Verschachtelungstiefe | 1 |
| Canvas-Ebenen | 5 |

## Beschreibung

see also:
updated for Pd version 0.51.
<= click
send <anything> -
list -
float - nonzero if connection is open , zero otherwise.
anything - messages sent back from netreceive objects.
-b: sets to binary mode (default 'FUDI')., f 43
connect <list> -
disconnect - close the connection., f 55
timeout <float> - TCP connect timeout in ms (default 10000).
listen <float , symbol> -
a number sets or changes the port number (0 or negative closes the port). Optional symbol is a hostname which can be a UDP multicast address or a network interface., f 55
send <anything> -
anything - messages sent from connected netsend objects., f 57
1) float - port number, f 45
2) symbol - UDP hostname or multicast address.
float - number of open connections for TCP connections., f 57
list -
(TCP connection only)
(if the -f flag is given)
address and port., f 49
list -
-b: sets to binary mode (default 'FUDI')., f 52
sends messages over the network., f 42
works like 'list' (old way), f 42
sends messages back to connected netsend objects., f 55
works like 'list' (old way), f 55
- send messages over a network connection.
- listen for incoming messages from network
-u: sets to UDP connection mode (default TCP).
-u: sets to UDP connection mode (default TCP)., f 52
-f: creates rightmost outlet for address & port., f 52
sets host and port number , an additional port can be set in UDP for listening back., f 42
SECURITY NOTE: Don't publish the port number of your [netreceive] unless you wouldn't mind other people being able to send you messages., f 53
- listen for incoming messages from network
TCP , FUDI
(0 or negative number to close)
<-- number of open connections
connection request (to 'localhost' and port 3000)
"1" if connection is open , "0" otherwise.
A connection request should specify the name or IP address of the other host and the port number. There should be a [netreceive] object on the remote host with a matching port number. More than one [netsed] can connect to a single [netreceive] object. More than one [netreceive] object cannot listen to the same port at the same time., f 85
UDP , FUDI
(UDP)
send back
<- number of connections, f 13
Example of TCP connection in binary mode. In this mode , messages consist only of numbers from 0 to 255 and lists are broken into separate numbers., f 39
Example of UDP connection in binary mode. Note you can use binary mode to send OSC messages , for instance (see help file of [oscformat]/[oscparse] for examples on this).
The Pd distribution includes "pdsend" and "pdreceive" standalone programs that work with [netsend] and [netreceive] in FUDI mode.
from [netsend] objects or other compatible clients), f 26
lists send messages back to connected [netsend] objects, f 27
'-f' flag creates rightmost outlet for address/port
same as list
By default the messages are ASCII text messages compatible with Pd (i.e. , numbers and symbols terminated with a semicolon -- the "FUDI" protocol). See examples to the right. A flag sets to binary messages instead (see below)., f 53
IPv4 multicast
IPv6 multicast
IPv4 messages (default)
IPv4 messages
IPv6 messages
As of 0.51 , Pd supports IPv6 addresses , [netsend] in UDP mode is fully "connectionless" and no longer closes if no one receives a UDP message , and [netsend] in TCP mode has a settable connect timeout which defaults to 10 seconds., f 71
IPv4 multicast
IPv6 multicast
IPv4 messages
listen for IPv6 TCP messages on localhost, f 22
any IPv4 and IPv6 messages (default)
IPv6 messages *)
IPv4 and/or IPv6 messages (system dependent!), f 26
*) On some systems you can also receive IPv4 messages. This certainly doesn't work on Windows!, f 50
By default , [netreceive] listens on all IPv4 and IPv6 interfaces , but you can restrict it to a specific interface , e.g. "127.0.0.1" to only receive IPv4 messages from the same computer.
[netreceive] accepts a hostname which can be a UDP multicast address or a network interface. Note that you can't specify a remote host - that is the job of a firewall.
TCP connect timeout in ms (don't set it too low)
send value
[netsend] supports sending IPv6 and multicast messages and will try to detect the IP version based on the given address or hostname. Hostname resolution favors IPv4 results for backwards compatibility in both [netsend] and [netreceive]., f 71
send value
- send messages over a network connection
<-- set or change port (can also be set via argument), f 27
lists send messages
As of 0.51 , Pd supports IPv6 addresses. Open subpatch for more details:, f 40
An old (pre-0.45) calling convention is provided for compatibility: a "0" or "1" for TCP or UDP respectively (as a single argument for [netsend] or as a second argument for [netreceive]:, f 27
(UDP port 3002)
The [netsend] object sends TCP ("stream") or UDP ("datagram") messages over the network , which can be received by [netreceive] objects on another machine running Pd. You can also use [netsend]/[netreceive] for intercommunication with other software on your machine (which can also be a different version/fork of Pd)., f 53
The "-b" flag specifies binary messages instead of FUDI , open subpatch below to see how this works., f 53
The '-u' flag sets to UDP mode - [netreceive] can't send messages back in this mode and doesn't have an outlet for number of connections. For connection back to a sender se subpacth below to the left., f 33
For connection back to a sender in UDP , open subpacth :, f 31
send back to sender, f 9
<--
An additional port argument is possible in the 'connect' message for UDP connections so you can have messages sent back from the receiver patch , but we do this with another [netsend] object., f 47
connect to port to talk back to sender, f 19
connect to receiver and port to listen back., f 23

## Ablauf

Ketten in Flussrichtung, ausgehend von den Quellen (Bedienelemente, `loadbang`, Zahlenfelder):

```text

msg „disconnect“ #12
└─▶ netsend #11  (inlet 0: Nachricht)
    ├─▶ tgl #23  (inlet 0: 0/1)
    │   └─▶ floatatom #22  (inlet 0: Wert)
    └─▶ print backwards  (inlet 0: beliebige Nachricht)

msg „listen 0“
└─▶ netreceive -f 3000, f 22  (inlet 0)
    ├─▶ print TCP-FUDI  (inlet 0: beliebige Nachricht)
    ├─▶ floatatom #15  (inlet 0: Wert)
    └─▶ print Address/Port  (inlet 0: beliebige Nachricht)

msg „listen 3000“
└─▶ netreceive -f 3000, f 22  (inlet 0)
    ├─▶ print TCP-FUDI  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ floatatom #15  (inlet 0: Wert)  … bereits oben
    └─▶ print Address/Port  (inlet 0: beliebige Nachricht)  … bereits oben

msg „disconnect“ #25
└─▶ netsend -u  (inlet 0: Nachricht)
    └─▶ tgl #35  (inlet 0: 0/1)

msg „connect localhost 3001“
└─▶ netsend -u  (inlet 0: Nachricht)
    └─▶ tgl #35  (inlet 0: 0/1)  … bereits oben

floatatom #28
└─▶ msg „send bar \$1“  (inlet 0: Bang löst Ausgabe aus)
    └─▶ netsend -u  (inlet 0: Nachricht)
        └─▶ tgl #35  (inlet 0: 0/1)  … bereits oben

msg „list TCP backwards“
└─▶ netreceive -f 3000, f 22  (inlet 0)
    ├─▶ print TCP-FUDI  (inlet 0: beliebige Nachricht)  … bereits oben
    ├─▶ floatatom #15  (inlet 0: Wert)  … bereits oben
    └─▶ print Address/Port  (inlet 0: beliebige Nachricht)  … bereits oben

msg „list TCP Message“
└─▶ listbox  (inlet 0: Liste)
    └─▶ netsend #11  (inlet 0: Nachricht)
        ├─▶ tgl #23  (inlet 0: 0/1)  … bereits oben
        └─▶ print backwards  (inlet 0: beliebige Nachricht)  … bereits oben

netreceive -u 3001
└─▶ print UDP-FUDI  (inlet 0: beliebige Nachricht)

msg „connect localhost 3000“
└─▶ netsend #11  (inlet 0: Nachricht)
    ├─▶ tgl #23  (inlet 0: 0/1)  … bereits oben
    └─▶ print backwards  (inlet 0: beliebige Nachricht)  … bereits oben

msg „1 2 3 4“
└─▶ listbox  (inlet 0: Liste)
    └─▶ netsend #11  (inlet 0: Nachricht)  … bereits oben
```

## Objekte

- `netsend` ×4
- `cnv 1 1050 1 empty empty empty 8 12 0 13 #000000 #000000 0` ×2
- `cnv 5 525 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 525 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 525 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 525 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 525 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 525 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 525 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 5 650 5 empty empty INLET: 8 18 0 13 #202020 #000000 0`
- `cnv 2 650 2 empty empty OUTLETS: 8 12 0 13 #202020 #000000 0`
- `cnv 2 650 2 empty empty ARGUMENTS: 8 12 0 13 #202020 #000000 0`
- `cnv 5 650 5 empty empty empty 8 18 0 13 #202020 #000000 0`
- `cnv 1 650 1 empty empty 1st: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 650 1 empty empty 2nd: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 650 1 empty empty flags: 8 12 0 13 #9f9f9f #000000 0`
- `netreceive` ×2
- `cnv 1 650 1 empty empty args: 8 12 0 13 #9f9f9f #000000 0`
- `cnv 1 650 1 empty empty rightmost: 8 12 0 13 #9f9f9f #000000 0`
- `fudiformat`
- `oscformat`
- `disconnect` ×8
- `print backwards` ×3
- `4 0 0 0 - - - 0` ×4
- `listen 0` ×2
- `listen 3000`
- `2 0 0 0 - - - 0`
- `tgl 19 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000 0 1` ×6
- `connect localhost 3001`
- `netsend -u` ×2
- `netsend 1`
- `send bar \$1`
- `netsend -u -b` ×3
- `netsend -b`
- `print TCP-binary`
- `17 0 255 0 - list - 0` ×2
- `1 2 3 4` ×2
- `print UDP-binary`
- `print Address/Port` ×2
- `loadbang`
- `\; list set 0 1 0 1`
- `connect localhost 3003`
- `connect localhost 3004`
- `netreceive -b 3003`
- `netreceive -u -b -f 3004`
- `list TCP backwards`
- `15 0 0 0 - - - 0`
- `list TCP Message`
- `netreceive -u 3001`
- `5 0 0 0 - - - 0` ×2
- `connect ff00::114 3005`
- `connect 239.200.200.200 3005`
- `connect ::1 3005` ×2
- `connect 127.0.0.1 3005`
- `connect localhost 3005`
- `listen 3005 ff00::114`
- `listen 3005 239.200.200.200`
- `listen 3005 ::1`
- `listen 3005 127.0.0.1`
- `listen 3005 localhost`
- `netreceive 3005 ::1, f 21`
- `listen 3005`
- `timeout 3000`
- `netreceive -u -f 3005`
- `print Address/Port, f 11`
- `print UDP-hostname`
- `print TCP-hostname`
- `connect localhost 3000`
- `netreceive -f 3000, f 22`
- `netreceive 3002 1`
- `print TCP-FUDI`
- `print UDP-FUDI`
- `1 2 3` ×2
- `10 0 0 0 - - - 0`
- `bng 19 250 50 0 empty empty empty 0 -10 0 12 #dfdfdf #000000 #000000` ×2
- `11 0 0 0 - - - 0`
- `connect localhost 3006 3007`
- `connect localhost 3007`
- `netreceive -u -b 3006`

