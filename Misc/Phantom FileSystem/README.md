# FTP Hidden (50 pts), misc

**Description (give to players):**
> Our admin set up a file server at `<HOST>` and is sure nothing sensitive can
> be seen. Prove them wrong.

**Flag:** `SPA{4n0nym0us_ftp_s33s_h1dd3n_th1ngs}` (static)

**Run:** `PUBLIC_IP=<server public IP> docker compose up -d --build`
(for a local test, leave `PUBLIC_IP` unset).

**Ports:** open TCP 2121 and 30100-30119 in the firewall/NSG.

**Hosting:** one shared instance. Do not use the CTFd per-player container
plugin: it publishes a single port, and FTP also needs the passive range.

**Troubleshooting:** if login works but `ls` hangs, `PUBLIC_IP` is wrong or
the passive ports are blocked.

**Solution:** see `solution/writeup.md`. Do not give `solution/` or `files/`
to players.

**Hints (unlockable):**
1. FTP often lets guests in without an account.
2. Read the notes. Not everything shows up in a plain listing.
3. Try `ls -a`.
