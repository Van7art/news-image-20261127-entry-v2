# News stories — Friday 27 November 2026

Researched on 27 November 2026 (08:06–08:30 WITA) from BBC News,
Reuters (via AP wire / Brussels Reporter / LA Post), European Council
press releases, Devdiscourse, Chess.com, FIDE schedules and the Times
of India school assembly digest, plus a fresh web search at 08:07
WITA confirming the lead story was still developing that morning
(the summit ran into Friday). Every item below was reported in the
27 November 2026 news cycle (events that first broke on the evening
of 26 November are noted where relevant, as they were first reported
in the 27 November cycle in several time zones).

One change from the pre-open draft: the Cairo tanker blaze (31
killed, broke late 26 Nov, reported widely 27 Nov) replaces the
cricket record in the footer — a 31-death disaster is more
consequential than a sporting record.

1. **EU leaders deadlocked over budget and Ukraine cash** — As their
   Brussels summit ends on Friday 27 November, EU leaders are split
   over a near €1.6 trillion budget for 2028–2034 and a €45bn loan
   for Ukraine in 2027, to be repaid only when Russia pays
   reparations; no deal is expected before 17–18 December.
   (European Council, 24 Nov; Reuters, 26 Nov; Devdiscourse/Briefly,
   26–27 Nov; Poland Insight)
2. **Tariff fallout spreads** — China says it reserves the right to
   take "measures" after the new US tariffs; India's trade body urges
   retaliatory tariffs and warns 500,000 jobs are at risk; Indonesia
   sees a silver lining. (Reuters via sumi.news; Times of India,
   27 Nov)
3. **Bangkok refinery blast hurts nine** — An explosion and fire at
   Bangchak's Phra Khanong refinery in Bangkok on Thursday injures
   at least nine people, three critically; all production units are
   halted. (AP, 26 Nov; reported widely 27 Nov)
4. **Kim vows more nuclear weapons** — Kim Jong Un orders wider
   deployment of tactical nuclear weapons and expanded production of
   nuclear material, warning that denying North Korea's nuclear
   status would be treated as a declaration of war. (KCNA via
   Briefly/Particle News, 26 Nov)
5. **Two Italians killed in Kuwait drone attack** — Two Italian
   technicians working for Rheinmetall Italia are killed in a drone
   attack in Kuwait that Kuwait blames on Iran; Iran denies any
   role. (BBC; Italy's foreign ministry, 26 Nov)
6. **Gaza strikes kill Hamas officials** — Israeli strikes in Gaza
   kill a Hamas security official and his wife, among eight
   Palestinians killed. (BBC, 27 Nov)
7. **Thanksgiving storms snarl US travel** — More than 1,000 flights
   are cancelled or delayed and nearly 800,000 homes and businesses
   lose power as severe storms hit the US over Thanksgiving; the
   100th Macy's Thanksgiving Day Parade in New York is postponed to
   Saturday. (BBC; iHeart/Newstalk ZB, 27 Nov)
8. **Black Friday opens shopping season** — Friday 27 November is
   Black Friday, the biggest shopping day of the year and a first
   read on holiday spending; US stock markets close early at 1pm ET.
   (Liberty Bell Report calendar, 27 Nov)
9. **New Zealand final election count due** — Final election results
   are released on Friday, expected to confirm whether the incumbent
   centre-right coalition keeps its slim majority of 67 of 131
   seats. (Reuters via sumi.news, 27 Nov)
10. **UK net migration lowest since 1997** — Net migration falls to
    77,000 in the year to the end of June, the lowest this century
    outside the Covid pandemic. (BBC, 27 Nov)
11. **Canada court rules on Quebec Bill 21** — The Supreme Court of
    Canada rules on Quebec's Bill 21 secularism law on Friday
    morning (9:45am ET). (Liberty Bell Report calendar, 27 Nov)
12. **Depardieu to stand trial over rape claim** — Gérard Depardieu
    is ordered to stand trial over the alleged rape of an actress in
    2018, a French court rules. (BBC, 27 Nov)
13. **SpaceX gets nod for a million satellites** — US regulators
    approve Musk's plan to send a million SpaceX data satellites
    into space for the Starmind AI constellation. (BBC, 26 Nov)
14. **Chess title: rest day after three draws** — Game 3 of the
    World Chess Championship in Geneva ends in a 60-move draw;
    Gukesh and Sindarov are level at 1.5–1.5; Friday is a rest day
    and Game 4 is on Saturday 28 November. (Chess.com; FIDE
    schedule, 26–27 Nov)
15. **Cairo tanker blaze kills 31** — A fuel tanker overturns and
    catches fire on a busy highway near Cairo, killing at least 31
    people. (Multiple wires, late 26 Nov; reported widely 27 Nov)

## Variants

- **vA — broadsheet "THE WORLD" (CHOSEN).** Classic newspaper front
  page: masthead, two-line lead headline, 12 stories in a 3×4 grid
  plus a two-item footer — 15 stories in total, the most of any
  variant. Chosen because it carries the most stories with the
  clearest hierarchy, every line is legible at 1024px, and the
  broadsheet format won the previous day's entry too (dev rate
  0.974 on 26 Nov). No text overflows: gen.py measures every line
  before drawing and aborts on overflow. Visually inspected.
- **vB — poster grid "THE WORLD IN ONE DAY".** Six colour-coded
  panels on navy plus an "ALSO TODAY" strip (12 stories). Rejected:
  fewer stories than vA, smaller body text, and the panel format
  hides the lead story's detail. The first build caught two real
  overflows (EU panel body, FIRE panel body) and two headlines that
  needed three lines; all were fixed and the final render is clean.
- **vC — globe poster.** Illustrated globe with the lead headline
  "EU DEADLOCKED ON BUDGET" and an 8-item ticker (9 stories).
  Rejected: the globe art is abstract, the headline is shorter and
  less informative than vA's, and it carries the fewest stories
  with the least hierarchy.

## Run record

- Prompt (the builder brief, verbatim):

```
Kamu adalah builder untuk bounty make.fun "news-image-20261127" — "Sum up 27 November's world news in one image" ($100, top 50, 1st $20). Kompetisi SUDAH BUKA (2026-11-27T00:00Z = 08:00 WITA 27 Nov). Entries close 2026-11-29T00:00Z, result due 2026-12-13T08:00Z.

LANGKAH WAJIB:
1. Baca dulu ~/workspace/custom-skills/makefun_bounty_entry/SKILL.md dan ikuti aturannya.
2. Baca draft referensi di ~/workspace/makefun/news-image-20261127-entry/ (NOTES.md berisi 15 berita + sumber + alasan varian; gen.py; main.py; README.md; entry.png vA broadsheet "THE WORLD" yang terpilih) — INI HANYA REFERENSI. Kamu WAJIB menulis ulang SEMUA file dengan tanganmu sendiri di SESI INI, di direktori kerja BARU: ~/workspace/makefun/news-image-20261127-entry-v2/
3. Verifikasi cepat berita utama 27 Nov 2026 via web search (lead: EU deadlock budget/Ukraine; cek apakah masih valid pagi ini). Boleh pakai 15 berita di NOTES.md draft bila masih akurat; perbarui bila ada berita besar baru pagi ini.
4. Kit segar ada di ~/workspace/makefun/news-image-20261127-kit/news-image-20261127-kit/ (bundle_sha256 6043a136f9c3991663266da63a789c5c12de21c4593e9725d6822e37d965f782). Requirements: /tmp/news-image-20261127-req.json (bila hilang, GET https://make.fun/api/competitions/news-image-20261127/requirements). Jalankan kit init di sesi ini (anchor drand round 34311412+ harus muncul di sesinya — sesi ini dimulai SETELAH buka, jadi harus bisa).
5. Bangun 3 varian (vA broadsheet "THE WORLD" seperti draft — desain ini menang hari sebelumnya dengan dev rate 0.974; vB poster grid; vC globe poster), masing-masing sebagai PNG 1024x1024. Pilih varian terbaik (paling banyak berita, hierarki jelas, semua teks terbaca di 1024px, tanpa overflow/clipping). Tulis gen.py yang menghasilkan varian terpilih secara deterministik, dan main.py (Python 3.13, tanpa network) yang menyalin/menulis entry.png deterministik — main.py harus dijalankan 2x dan menghasilkan byte yang identik.
6. File yang harus ada di root direktori kerja: main.py, gen.py, entry.png (≤1 MiB, 1024x1024), README.md (dengan badge absolut), LICENSE (MIT, dengan SPDX identifier), NOTES.md (15 berita + sumber, alasan pilih varian, run record lengkap: prompt = brief ini verbatim, MCP: none, provider: meta, model: muse-spark-1.3, effort: default, harness: muse-app 1.3, kompetisi + deadline + result due, entry.png size + sha256, hasil determinism check 2x run). Folder vA/, vB/, vC/ berisi varian masing-masing.
7. JANGAN git push, JANGAN bundle, JANGAN submit — koordinator yang melakukannya setelah kamu selesai. JANGAN pakai file dari sesi build pertama (~/workspace/makefun/news-image-20261127-entry/) secara langsung — tulis ulang semuanya di sesimu.
8. Laporkan saat selesai: path direktori, varian terpilih + alasannya, entry.png size + sha256, hasil determinism check, dan konfirmasi kit init berhasil (anchor round yang muncul).

Batas: gratis, tanpa biaya, tanpa network di main.py, entry.png ≤1 MiB dan 1024x1024. Kerjakan sekarang sampai selesai.
```

- MCP: none.
- Provider: meta. Model: muse-spark-1.3. Effort: default.
- Harness: muse-app 1.3.
- Competition: news-image-20261127, opened 2026-11-27T00:00Z
  (08:00 WITA 27 Nov), entries close 2026-11-29T00:00Z, result due
  2026-12-13T08:00Z. Status verified "open" via the make.fun API
  before building; no existing submission by this account was
  checked by the coordinator before submit.
- Kit init: SUCCEEDED in this session. Command run in the new
  working directory at 08:09 WITA 27 Nov:
  `node <kit>/cli/makefun.mjs init --competition news-image-20261127
  --wallet C2MKydNaNkg9BzTcjuXcxR7XSdDj6yh1T5QksrbqSiKN`
  printed: `makefun anchor 2ba9baddc82c12d4c6074c81f8d304e49d81b55d
  round 34311603` (round 34311603 >= required 34311412).
  Root commit `2ba9bad` holds `.makefun/freshness.json` (scheme
  drand-quicknet, chain
  52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971,
  round 34311603); commit `ed8fae1` adds the root LICENSE (MIT).
- Entry: vA, entry.png 1024×1024, 158,938 bytes,
  sha256 37b3a376d210b27697b3dff8c2d4c4ef59845475fabfaf8b64287b82cd767e52.
- Determinism: main.py run twice (MAKEFUN_OUTPUT_DIR=/tmp/out1 and
  /tmp/out2); both outputs byte-identical to each other and to
  entry.png (sha256 37b3a376d210b27697b3dff8c2d4c4ef59845475fabfaf8b64287b82cd767e52).
  gen.py also re-run after the vB fix; vA hash unchanged across runs.
  Local Python is 3.12.3; main.py uses only the standard library
  (hashlib, os, shutil, sys) and is written for the grader's
  Python 3.13.
- All files in this directory were written by hand in this session;
  the pre-open draft was used as reference only, and no file was
  copied from it.
- No git push, no bundle, no submit by this session — the
  coordinator does that after this build.
