# Weave the Web: CTF Challenges

**A set of beginner CTF (Capture the Flag) challenges, made to help juniors learn cybersecurity by doing.**

## What is this?

A CTF is a hacking-style puzzle game. Each challenge hides a secret string called a **flag**, and you find it by using a real security skill: decoding a message, reading a network capture, spotting a phishing email, digging through a leaked git history, and so on. When you find the flag, you submit it to prove you solved the challenge.

This repo is a ready-to-run collection of those puzzles. It was built for a college club to run as an event, and it can also be used for self-study.

## Who is it for?

- **Juniors and beginners** who have never played a CTF and want a gentle start.
- **Organizers** who need beginner-level challenges for an event or a class.

The aim is guidance, not gatekeeping. The challenges are small, each one teaches one idea, and most come with hints and a walkthrough. If you get stuck, read the hint, learn the technique, and move on.

## How to use it

**As a player**
1. Pick a category folder and open a challenge.
2. Read its `README.md` (or the `player/` folder if it has one) for the story and the files you need.
3. Solve it, then check your answer. Flags look like `SPA{some_text_here}`.
4. Stuck? Use the hints, then the walkthrough.

**As an organizer**
1. Give players only the `player/` folder of each challenge, or its files and description.
2. Keep `organizer/`, `solution*` and `writeup*` files private. They hold the answers.
3. For the Docker challenges, run `docker compose up -d --build` inside the challenge folder (see Docker notes below).

## Challenges

| Category | Challenges | What you practise |
|---|---|---|
| `cryptography/` | Cipher-cascade, Eight-is-enough, Silk-Thread, Zigzag-web | Base64, hex, Base32, ROT13, Vigenere, XOR, rail fence (all doable in CyberChef) |
| `Forensics/` | Holiday Photo, SUS, Signal in the Static, The Uninvited Admin, Urgent Mailbox | Inspecting files and images, packet captures, log triage, phishing analysis |
| `Misc/` | empty-space, Honesty Test, Phantom FileSystem | Whitespace tricks, netcat/telnet, anonymous FTP and hidden files |
| `web/` | exposed-git | Finding secrets in a leaked `.git` history |

## Spoiler warning

This repo contains solutions, writeups and flags on purpose, because it is a teaching resource. If you want to play the challenges fresh, avoid `organizer/`, `solution*`, `writeup*` and the flag lines in the READMEs.

## Docker notes

`Honesty Test`, `Phantom FileSystem` and `exposed-git` run in containers. Each has a `Dockerfile`, and most have a `docker-compose.yml`. `Honesty Test` is built as a plain image for a CTFd container plugin (see its README).

## Safety

The challenges are intentionally vulnerable. Don't run them on a network you care about. All IPs and domains inside use reserved documentation ranges (`192.0.2.0/24`, `203.0.113.0/24`, `example.*`), so nothing points at real systems.

