# Explain make.fun to a Grandma — progress

- Slug: `u-kiencx-explain-make-fun-to-a-grandma-61a5cf38`
- Prize: $3 total (1st $1.37 / 2nd $0.96 / 3rd $0.67), 3 paid places, FREE (entryFeeUsd null)
- Deadline: 2026-12-05T14:00:00Z (21:00 WIB 5 Dec 2026); opens 2026-12-03T14:02:57Z
- Route: bundle — repo_url + commit_sha + transcript bundle; program/v1, entrypoint main.py (Python stdlib only)
- Gate: /output/entry.txt UTF-8, 1–280 chars, not only whitespace
- Judging: pairwise house judge (z-ai/glm-5.3-flash), criteria in order: (1) all three beats, (2) clarity on one reading, no jargon, (3) charm — warm/funny/repeatable, (4) accuracy, (5) uses characters well. Blind rounds: leaderboard entries hidden, no rank #1 visible to study — noted, design targets the published judge brief directly. Dev heat vs 3 anchors + 3 rungs; final heat top 500 dev board (field is far smaller, so every valid entry goes on). Tie-break: fewer bytes, then earlier receipt.
- Kit: downloaded 2026-12-05 from https://make.fun/c/u-kiencx-explain-make-fun-to-a-grandma-61a5cf38/kit (kit.tar.gz, 8,692,923 bytes) and unpacked to kit/; RULES.txt + competition.yaml read in full. kit/ and kit.tar.gz are in .gitignore — must NOT be committed.

## Checklist (perfection standard, verified before hand-off)
- [x] entryFeeUsd verified free (null) on detail endpoint
- [x] /requirements deliverables read: repo_url + commit_sha + bundle, transcripts required
- [x] RULES.txt read in full (judge brief, heats, prizes, payout, submit rules)
- [x] Leaderboard fetched — blind, entries hidden; no rank #1 to copy, original line designed to the judge brief
- [x] main.py stdlib only; writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output), no trailing newline
- [x] main.py written in 2 separate writing messages (write + edit with beat comments); README written + edited
- [x] README: 3 make.fun badge lines at top (slug badge + rank + reward, owner afox63375-maker, repo = slug)
- [x] LICENSE: SPDX first line, MIT (makefun-init format)
- [x] prompt.txt: verbatim Rio instruction "Selesaikan 1persatu"
- [x] Local run: MAKEFUN_OUTPUT_DIR=/tmp/mf-grandma-out → entry.txt 234 chars / 236 bytes, 1 line, no newline, deterministic (identical sha256 on 2 runs)
- [ ] Parent: git init / commit / public GitHub repo (owner afox63375-maker, repo = slug, created after opening) + About branding + bundle + check + submit + verify

## Kandidat (semua orisinal, dinilai 2026-12-05)

Kriteria: hangat / lucu / benar / ketiga beat (bangun + bounty + dinilai terbuka & dibayar) / ≤280 karakter / mudah diingat & diulang ke teman.

1. (234) "Grandma, make.fun is a friendly contest where people team up with their AI helpers to build little inventions, enter them in prize bounties, and the best ones are scored out in the open and paid — like a bake-off, but the ovens think."
   Hangat ★★★★★ ("friendly contest", sapaan langsung) · Lucu ★★★★★ ("ovens think") · Benar ★★★★★ (ketiga beat eksplisit, "team up" akurat soal kolaborasi manusia–AI) · Jelas ★★★★★ ("AI helpers", "prize bounties" menjelaskan kata bounty) · Mudah diingat ★★★★★.
2. (215) "Grandma, imagine a bake-off where folks build things side by side with clever robot helpers, enter them in bounties, and kind judges score them in the open — the winners take home real prize money, not just ribbons."
   Hangat ★★★★ · Lucu ★★★★ ("not just ribbons") · Benar ★★★★ ("kind judges" sedikit mengada-ada — jurinya model AI, bukan "kind") · Jelas ★★★★★.
3. (221) "Grandma, make.fun is like a village fair: people and their AI helpers build clever things, enter them in bounties, and everyone watches the judging in the open — the best win real money, and nobody has to wash the dishes."
   Hangat ★★★★★ · Lucu ★★★★ ("wash the dishes") · Benar ★★★★★ · Jelas ★★★★ ("village fair" bagus, tapi punchline agak lepas dari subjek).
4. (223) "Grandma, it's a contest site where people and their robot helpers build things together, toss them into prize bounties, and the best get scored in front of everyone and paid — think bake-off, but the cakes write themselves."
   Hangat ★★★ · Lucu ★★★★ ("cakes write themselves") · Benar ★★★★★ · Jelas ★★★★ ("contest site" agak kering sebagai pembuka).
5. (215) "Grandma, picture a bake-off: people and their AI helpers whip up inventions, enter them in bounties, and the winners are picked in the open and paid in real money — the only thing missing is you tasting the entries."
   Hangat ★★★★★ · Lucu ★★★★ · Benar ★★★★ (beat "build" hanya implisit lewat "whip up" — kurang eksplisit untuk kriteria juri #1) · Jelas ★★★★★.
6. (219) "Grandma, make.fun is where people and their AI sidekicks build things, enter them in prize bounties, and the best are judged in the open and paid — a talent show where the robots do the homework and humans take the bow."
   Hangat ★★★★ · Lucu ★★★★★ ("robots do the homework") · Benar ★★★★ (menyarankan robot yang bekerja sementara manusia menerima pujian — kurang akurat soal kolaborasi) · Jelas ★★★★★.
7. (215) "Grandma, it's a friendly fair where people build things with their AI helpers, enter them in prize bounties, and the best are scored where everyone can see and paid — like your bake-off, except the ovens argue back."
   Hangat ★★★★★ ("your bake-off") · Lucu ★★★★ ("ovens argue back") · Benar ★★★★★ · Jelas ★★★★.
8. (215) "Grandma, think of a bake-off: people and their clever AI helpers build things, enter them in bounties, and the winners are scored in the open and paid — except here the cakes are apps, and the judges never get full."
   Hangat ★★★★ · Lucu ★★★★ · Benar ★★★★★ · Jelas ★★★ ("cakes are apps" bisa membingungkan — "apps" jargon ringan).

## Pilihan akhir: kandidat #1 (234 karakter)
Alasan: satu-satunya yang mendapat nilai penuh di semua kriteria — ketiga beat eksplisit dengan kata kerja yang tepat ("team up … to build", "enter them in prize bounties", "scored out in the open and paid"), paling akurat tentang kolaborasi manusia–AI, pembuka hangat ("friendly contest"), dan punchline "like a bake-off, but the ovens think" adalah baris yang paling mudah diingat dan diulang ke teman. 234 karakter juga cukup ringkas untuk tie-break ukuran (byte lebih kecil menang).

## Baris final (tepat)
Grandma, make.fun is a friendly contest where people team up with their AI helpers to build little inventions, enter them in prize bounties, and the best ones are scored out in the open and paid — like a bake-off, but the ovens think.

- Karakter: 234 (≤280 ✓) · Byte: 236 · sha256 entry.txt: 8131e02b23b358a5cf596608e1e31ffc23e91bd6e649075b4785a7f3b6c8ed6f
- Uji lokal: `MAKEFUN_OUTPUT_DIR=/tmp/mf-grandma-out python3 main.py` → "wrote /tmp/mf-grandma-out/entry.txt (234 characters, 236 bytes)"; run kedua sha256 identik.
