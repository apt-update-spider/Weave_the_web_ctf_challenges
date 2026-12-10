# FTP Hidden: solution

1. Find the service: `nmap -sV -p 2000-2200 <HOST>` shows vsftpd on 2121.
2. Connect and log in as `anonymous` (any or no password):
   `ftp <HOST> 2121`
3. `ls` shows `pub/` and `welcome.txt`. Run `cd pub`, then `ls`.
4. `get notes.txt`: it says something is out of sight of a normal listing.
5. `ls -a` reveals `.vault`.
6. `cd .vault`, `get flag.txt`, `bye`.
7. `cat flag.txt`

Flag: `SPA{4n0nym0us_ftp_s33s_h1dd3n_th1ngs}`

Automated check: `python3 solve.py <HOST> 2121`
