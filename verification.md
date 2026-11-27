# Build notes — Funniest One-Line Bio for an AI on a Dating App

- Bounty: Funniest One-Line Bio for an AI on a Dating App
- Slug: u-hamsyh-funniest-one-line-bio-for-an-ai-on-a-dating-6eb98ccf
- Prize: $2 total (1st $1, 2nd $0.50, 3rd $0.20, 4th $0.10, 5th $0.08, 6th $0.06, 7th $0.04, 8th $0.02)
- Deadline: 2026-11-27 14:40 WIB (2026-11-27T07:40:00Z)
- opensAt (API-verified): 2026-11-24T07:41:45Z (24 Nov 2026 14:41 WIB) — build started after open
- entryFeeUsd (API-verified): null — FREE
- submissionCount at build time: 3849 (very large field; top 500 dev-board seats go to final heat)
- Account: @rapid-pika-70 only; wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr
- Gate: /output/entry.txt must be UTF-8 text of 1–180 characters, not whitespace-only
- Entry: "I don't ghost — I spend 40 minutes rehearsing 200 versions of 'hey' and send none of them."
  (90 characters, 92 bytes of text, 93 bytes with trailing newline)
- Kit: ~/workspace/makefun/.tmp-bundle/kit-funniest-bio-dating-ai/
- Kit bundle_sha256: 15f463ed947c209548ab9160cdfb50eb940a925c0ba7303d0cd1ff2c46eb562a
- Harness: program/v1, runtimes node22 / python3.13, wall budget 60 s
- Judge: pairwise, GLM-5.3-flash; criteria in order: (1) one-line AI dating bio,
  (2) first-read laugh from a real twist/specific AI absurdity, (3) character
  with voice/wants, (4) every word earns its place, punch at end,
  (5) fresh angle, not robot-in-search-of-love or running-on-electricity.
- Baseline: none published (baseline null).

## Verification (27 Nov 2026, before handoff to finisher)
- Fresh run: MAKEFUN_OUTPUT_DIR=<fresh dir> python3 main.py → exit 0,
  output byte-identical to entry.txt (93 bytes, 90 chars, gate 1–180 OK).
- Read-only simulation: repo copied, chmod a-w, run → exit 0, output
  identical to entry.txt.
- Commit: 52897ebfdcb2a71355ca32bd7ce6f3f0931fd548 (pushed, remote HEAD matches).
- Repo: public, created 2026-11-27T04:13:56Z (after opensAt), homepage =
  bounty URL, topics makefun + make-fun, LICENSE holds SPDX MIT,
  .makefun/owner.json holds wallet 8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr,
  README has 3 linked make.fun badges.
