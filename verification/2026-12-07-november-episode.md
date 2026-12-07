# November episode: figure and statement verification, 7 December 2026

Pre-publication check of `site/annotations/2026-11-insurance-flipped.md`
("Insurance flipped"). Every figure and every paraphrased claim in the
episode was checked against its source before publication. This record is
not a locked prediction; the episode's interpretation is the author's.

## Method

`verification/2026-12-07-check-november-episode.py` asserts each item and
stops on the first mismatch. Run from the repository root:

```bash
.venv/bin/python -I verification/2026-12-07-check-november-episode.py "$PWD"
```

Result on 7 December 2026: 55 items, 0 mismatches. Each item also asserts
that the episode contains the text being checked, so an edit to the episode
that drifts from its source fails the check.

- **Minutes**: `data/raw/2026-11-minutes.txt`, sha256 `91794b28…5294`,
  matching `data/index.json`. Paragraph numbers are the Bank's.
- **September minutes**: `data/raw/2026-09-minutes.txt`.
- **Scores and probabilities**: `data/predictions/lock-2026-*.json`, and the
  hand scores in DECISIONS.md (2026-10-04, 2026-11-24), recomputed.
- **Results before and after the ingest**: `data/ladder_v1.json` and
  `data/inference_v1.json` at `d438ef4` (96 documents) and `48e2e5b` (97).
- **Vacancies**: the lock rationale and `verification/2026-11-03.md`.

## Independent cross-checks

- **The Bank's PDF of the minutes** (Monetary Policy Summary and minutes,
  November 2026) was read separately from the scraped HTML. It gives the
  same figures: Brent $108 and gas 216p over the 15 UK working days ending
  27 October; 38% and 81% above the July Report; September CPI 3.5% with
  around 1 percentage point of direct energy; staff near-term projection of
  around 4½% in 2027 Q1 and around 5% in 2027 Q2; 8–1, Mann for 0.5pp.
- **ONS, Jobs and vacancies in the UK: October 2026** (20 October): early
  estimate down 21,000 (2.9%) to 691,000 in July–September versus
  April–June 2026. This is the figure the rationale used. A later release
  (17 November, August–October) gives 690,000, down 22,000. It postdates
  the lock and the meeting, and the episode states the rationale's figure,
  so it does not change the text.

## Items checked

| Item | Source | Location or derivation |
|---|---|---|
| minutes text is the ingested file | data/raw/2026-11-minutes.txt | sha256 91794b2868624fe9… = index.json |
| 8–1 to raise to 4% | minutes | Monetary Policy Summary |
| Mann half a point | minutes | para 20; para 22 (to 4.25%) |
| first rise since August 2023 | index.json | previous increase: minutes-2023-08, to 5.25% |
| run of six meetings at 3.75% | index.json | minutes-2026-02, minutes-2026-03, minutes-2026-04, minutes-2026-06, minutes-2026-07, minutes-2026-09 maintained; minutes-2025-12 cut to 3.75% |
| no member voted to hold | minutes | para 22 (8 for 0.25pp; Mann 0.5pp) |
| 15 working days to 27 October | minutes | para 3 |
| Brent $108, gas 216p | minutes | para 3 |
| 38% / 81% above July Report | minutes | para 3 |
| CPI 3.5% Sept, ~1pp direct energy | minutes | para 4 |
| staff ~4½% 2027 Q1, ~5% Q2 | minutes | para 6 (staff near-term projection, energy prices to 27 October) |
| 'one-for-now' quote | minutes | Taylor's statement |
| p(hike) 89.55% | lock-2026-11.json | m0 and rationale |
| decision Brier 0.0218 | lock-2026-11.json | scores.m0; recomputed 0.1045²×2 |
| always-hold 2.0000 now | lock-2026-11.json | scores.always_hold_reference |
| always-hold perfect July and September | lock-2026-07/09.json | both 0.0 |
| vote bin 5+ at 0.8955 | DECISIONS 2026-11-03 | pre-registered table |
| vote Brier 0.0171 | recomputed | 0.005²+0.025²+0.0745²+0.1045²; DECISIONS 2026-11-24 |
| September vote Brier 0.3400 | DECISIONS 2026-10-04 | recomputed |
| vacancies −21,000 to 691,000 | lock + verification/2026-11-03.md | ONS, 20 October; July–September vs April–June |
| index 1.4286; 7 hits, 5 hawkish | index.json | abg_hawk 5, abg_dove 2 |
| trailing mean 1.1786 | index.json | mean of minutes-2026-04, minutes-2026-06, minutes-2026-07, minutes-2026-09 |
| three fewer hawkish read neutral | arithmetic | 2 hawkish, 2 dovish = 1.0 |
| 63 scheduled meetings | ladder_v1.json @48e2e5b | n_scheduled |
| L3 skill −0.6250 → −0.6285 | ladder_v1.json d438ef4 → 48e2e5b | headline_scores_scheduled_only.L3 |
| Spec 3 p 0.0375 → 0.0390 | inference_v1.json d438ef4 → 48e2e5b | full_sample, lagged_index p |
| skew variant 0.0477 → 0.0486 | inference_v1.json d438ef4 → 48e2e5b | full_sample, skew-controlled, lagged_index p |
| September called it one meeting from losing significance | 2026-09 episode | section 4 |
| full sample from January 2019 | DECISIONS 2026-11-02 | protocol |
| lock 16 December | DECISIONS 2026-12-07 | lock-date entry |
| 7 of 9 directions | lock rationale vs minutes | called 7 to raise, all 9 raised |
| little sign of indirect effects | minutes | para 4 |
| limited evidence of second-round effects | minutes | para 7 |
| the eight: evidence limited, would build over time | minutes | para 19 |
| Greene expects further rises | minutes | Greene |
| Pill expects further rises | minutes | Pill |
| Lombardelli: likely case for another soon | minutes | Lombardelli |
| Bailey can see the argument | minutes | Bailey |
| Breeden: meeting by meeting | minutes | Breeden |
| Ramsden: meeting by meeting | minutes | Ramsden |
| Taylor would not rule out a cut | minutes | Taylor |
| Dhingra: insurance, conditions for higher for long | minutes | Dhingra |
| Dhingra: conditions for holding higher for long | minutes | Dhingra |
| rationale: case for waiting | lock rationale | lock rationale, para 4 |
| September Taylor: evidence of propagation, not energy ticks | September minutes | Taylor |
| September Taylor: burden of proof | September minutes | Taylor |
| September Dhingra: clearer read on scale of shock | September minutes | Dhingra |
| September Dhingra: avoid pre-emptive tightening | September minutes | Dhingra |
| November Taylor: lacks evidence | minutes | Taylor |
| November Taylor: two conditions, first failed | minutes | Taylor |
| November Taylor: shock about doubled the impulse | minutes | Taylor |
| November Dhingra: late or weak pass-through | minutes | Dhingra |
| September: existing stance as insurance (Taylor) | September minutes | Taylor |
| September: existing stance as insurance (Dhingra) | September minutes | Dhingra |
| hits: 3 collective, all hawkish; 4 in statements netting to zero | minutes + abg_2012 pairs | higher prices (H) para 3; higher prices (H) para 4; high inflation (H) member: Megan Greene; high inflation (H) member: Catherine L Mann; stronger inflationary (H) para 17; low inflation (D) member: Megan Greene; weaker inflation (D) member: Clare Lombardelli |
