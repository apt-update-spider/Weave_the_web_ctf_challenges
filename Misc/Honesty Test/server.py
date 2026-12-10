#!/usr/bin/env python3
"""Telnet Hello: asks for a name, logs it, then asks about love."""
import json
import os
import re
import socketserver
import sys
import threading

FLAG = "SPA{n3tc4t_1s_y0ur_fr13nd}"
PORT = 2323
DATA_FILE = os.environ.get("DATA_FILE", "/data/names.json")
LOCK = threading.Lock()


def save_name(name, loved):
    """Log the name to stdout (docker logs) and to a JSON file grouped by answer."""
    group = "loved" if loved else "not_loved"
    print(f"[{group}] {name}", file=sys.stdout, flush=True)
    with LOCK:
        data = {"loved": [], "not_loved": []}
        try:
            with open(DATA_FILE) as f:
                data.update(json.load(f))
            data[group].append(name)
            os.makedirs(os.path.dirname(DATA_FILE) or ".", exist_ok=True)
            with open(DATA_FILE, "w") as f:
                json.dump(data, f, indent=2)
        except FileNotFoundError:
            os.makedirs(os.path.dirname(DATA_FILE) or ".", exist_ok=True)
            data[group].append(name)
            with open(DATA_FILE, "w") as f:
                json.dump(data, f, indent=2)
        except (ValueError, OSError) as exc:
            print(f"could not write {DATA_FILE}: {exc}", file=sys.stderr, flush=True)


def clean_name(raw):
    """Keep it printable and short so players can't junk up the file."""
    text = raw.decode("utf-8", "ignore")
    text = re.sub(r"[^\w .'-]", "", text).strip()
    return text[:32]


class Handler(socketserver.StreamRequestHandler):
    def ask(self, prompt):
        self.wfile.write(prompt.encode())
        line = self.rfile.readline(128)
        return line if line else None

    def handle(self):
        self.wfile.write(b"Welcome to the Telnet Hello service!\r\n\r\n")

        name = ""
        while not name:
            raw = self.ask("What's your name? ")
            if raw is None:
                return
            name = clean_name(raw)

        while True:
            raw = self.ask("Are you in love with anyone? (yes/no) ")
            if raw is None:
                return
            answer = raw.strip().lower()
            if answer in (b"yes", b"y"):
                save_name(name, True)
                self.wfile.write(f"Love wins, {name}: {FLAG}\r\n".encode())
                return
            if answer in (b"no", b"n"):
                save_name(name, False)
                self.wfile.write(b"eyes close, chin up\r\n")
                return
            self.wfile.write(b"Please answer yes or no.\r\n")


class Server(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


if __name__ == "__main__":
    with Server(("0.0.0.0", PORT), Handler) as s:
        s.serve_forever()
