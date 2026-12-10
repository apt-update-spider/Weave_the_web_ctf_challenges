# ICMP Message (50 pts, easy)

**Description (give to players):**
> We captured some ping traffic from a workstation. Pings are supposed to be
> boring, but one of them is carrying a message. Can you read it?
> Provide `capture.pcap`.

**Flag:** `SPA{1cmp_p4yl04ds_t3ll_t4l3s}`

**Build:** `python3 make_pcap.py` (no dependencies) writes `capture.pcap`.
Give only `capture.pcap` to players, not the script.

**What's inside:** 16 packets (8 pings, each a request + reply). Seven pings
carry the normal `abcdefghijklmnopqrstuvwabcdefghi` payload. One ping
(packets 9 and 10) carries the flag as plain text.

**Solution (any of these):**
1. Wireshark: open the file, click through the packets and look at the
   bytes pane at the bottom. Packet 9 shows the flag in the ASCII column.
2. Wireshark filter: `icmp contains "SPA"` leaves only the flag packets.
3. Command line: `strings capture.pcap | grep SPA`

**Hints (unlockable):**
1. Open the file in Wireshark and look at the data inside each packet.
2. Most pings carry `abcdefgh...`. One of them doesn't.
