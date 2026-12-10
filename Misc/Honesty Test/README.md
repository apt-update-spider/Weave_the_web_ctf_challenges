# Telnet Hello (50 pts), container challenge

**Description (give to players):**
> An old service is waiting for you. Start your instance, connect with netcat
> or telnet, and answer its questions.

**Flag:** `SPA{n3tc4t_1s_y0ur_fr13nd}` (static)

**Build the image** on the Docker host the CTFd container plugin uses:
```
docker build -t telnet-hello:latest .
```
Do not use `docker compose` or `network_mode: host`. The plugin starts the
container itself.

**Plugin settings:** image `telnet-hello:latest`, internal port `2323`,
connection type `tcp`, static flag above, expiry 30 to 60 minutes. Open the
plugin's published port range in the firewall/NSG.

**Solution:** `nc <HOST> <PORT>`, enter any name, answer `yes` to
"Are you in love with anyone?" and the flag is printed. Answering `no` prints
`eyes close, chin up` (no flag); the player can reconnect and answer `yes`.

**Name log:** each name is printed to the container log
(`docker logs <container>`) as `[loved] Name` or `[not_loved] Name`, and also
saved to `/data/names.json` inside that instance. The file is lost when the
instance is deleted, so use the logs if you need the record.

**Hints (unlockable):**
1. `nc` (netcat) or `telnet` can talk to any TCP port.
2. Think about what answer gets you the flag.
