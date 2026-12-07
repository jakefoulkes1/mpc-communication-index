# LOCKDAY 2026-12 — December runbook

Prepared 7 December 2026, following `LOCKDAY-2026-11.md` and `LOCKDAY.md`.
Lock **Wednesday 16 December 2026, after 07:00 GMT** (announcement-minus-one,
DECISIONS.md 2026-12-07); meeting ends 16 December; announcement
**Thursday 17 December 2026, 12:00 GMT**. Read CLAUDE.md and DECISIONS.md
first. Use `.venv/bin/python` on the Mac. Stop on failed checks; no force,
overwrite, freshness bypass or retagging. Science is frozen. Never change the
July, September or November lock files.

## Differences from November

- **Lock date: minus-one, not minus-two.** Jake chose 16 December so the
  call can use November CPI, published 07:00 GMT on 16 December. Same
  deviation as September; recorded in DECISIONS.md 2026-12-07 with a
  `LOCK_DATE_OVERRIDES` row, before the lock. The lock must be timestamped
  after 07:00 GMT on 16 December. The labour market release (07:00 GMT,
  15 December) is already out by then.
- **November ingest first.** The November minutes, votes, benchmark and
  results must be committed, stamped and pushed before the lock. The
  rehearsal must report `index_current_doc_id` = `minutes-2026-11`. If it
  reports `minutes-2026-09`, stop: the lock would carry a stale reading.
- **Git state.** Local `main` must be clean and level with `origin/main`,
  which holds the 24 November outcome commits (`6ffd779`, `d438ef4`).
  Unpublished presentation work must be parked off `main` first.
- **Move size.** m0 assumes a ±25bp move. In November Mann voted for 50bp.
  If the curve implies more than 25bp, m0's hike probability clips at 1.
  Report `implied_change_bp`; do not adjust it.
- **Vote-split bins: settled 7 December** (DECISIONS.md 2026-12-07). Six
  bins: 0–2, 3, 4, 5–6, 7–8, 9 votes for a hike. A vote for any increase,
  whatever its size, counts once. The hike-side bins sum to the hike
  probability. Jake supplies all six probabilities at the lock.
- **File encoding.** `lock.py` writes escaped JSON. November's rationale was
  saved as raw UTF-8, so the scorer's rewrite touched it (24 November
  entry). Fill `point_call` and `rationale` with
  `json.dumps(payload, indent=2)`, unchanged otherwise, so scoring later
  touches `outcome` and `scores` only.
- **Calendar.** After this lock the next meeting is 4 February 2027, where
  the risk-management series is due. Check the site's "next" date reads it.

## 1. Pre-flight on 16 December, after 07:00 GMT

Check for local work and get level with GitHub without rewriting history:

```bash
git status --short
git pull --ff-only
git log --oneline origin/main..HEAD
```

Any further preparation records must be committed, stamped and pushed
before the lock commit. The vote-split bins are already registered. Run the full suite:

```bash
.venv/bin/python -m pytest -q
```

## 2. Fresh curve check

Fetches the latest curve and SONIA and reports what m0 would be, before Jake
chooses anything:

```bash
.venv/bin/python - <<'PY'
import datetime as dt
from pipeline.market.ois import latest_forward_curve, latest_sonia
from pipeline.predict.lock import assert_curve_is_fresh, index_stats
from pipeline.predict.market_probs import months_between, market_probs_for_meeting
c = latest_forward_curve(); s = latest_sonia()
assert_curve_is_fresh(c['as_of_date'])
a = dt.date.fromisoformat(c['as_of_date'])
print('curve', a, '| sonia', s)
for m, r in list(zip(c['maturities_months'], c['forward_rates_pct']))[:4]:
    print(m, 'months ->', a + dt.timedelta(days=round(m*30.436875)), r)
print('meeting+3 months:', months_between(a, dt.date(2026, 12, 20)))
print(market_probs_for_meeting(c, s, dt.date(2026, 12, 17)))
print(index_stats())
PY
```

Report the curve and SONIA dates, the first four nodes with dates, whether
meeting+3 clips to the first node, `implied_change_bp`, m0 cut/hold/hike and
the index reading with its document id. Where the first node falls relative
to 17 December and 4 February is the question November's rationale asked;
report it, do not interpret it. Then wait for Jake's point call, exact
rationale, decision distribution and vote-split distribution. Do not choose
them or copy November's.

A rehearsal, if wanted, uses a non-lock name:

```bash
.venv/bin/python -m pipeline.predict.lock 2026-12-17 rehearsal-2026-12-16
```

## 3. Write the lock once

```bash
.venv/bin/python -m pipeline.predict.lock 2026-12-17 lock-2026-12
```

Check the JSON against the fresh inputs. Fill only Jake's `point_call` and
`rationale`, exactly as supplied, written escaped (see above). Preserve m0,
hashes, timestamp, outcome and scores. Validate and show the whole file, then
**wait for Jake's go**:

```bash
.venv/bin/python -m json.tool data/predictions/lock-2026-12.json
```

## 4. Generated surfaces

The fallback reads the track JSON, so the track builder runs first:

```bash
.venv/bin/python -m pipeline.build_track_record
.venv/bin/python -m pipeline.build_fallbacks
```

Verify the card carries
`data-prediction-file="data/predictions/lock-2026-12.json"`, locked styling,
the exact rationale, probabilities and a pending outcome, in both the static
and scripted card. Then check tests and the diff; the three old lock diffs
must be empty:

```bash
.venv/bin/python -m pytest -q
git diff --check
git diff -- data/predictions/lock-2026-07.json data/predictions/lock-2026-09.json data/predictions/lock-2026-11.json
git status --short
git diff
```

## 5. Commit, tag, stamp, push

Tag the lock content commit before stamping:

```bash
git add data/predictions/lock-2026-12.json data/track_record.json index.html methodology.html episodes.html README.md
git commit -m "Lock call for 17 December 2026"
git tag -a lock-2026-12 -m "Pre-registered call: 17 December 2026 MPC"
```

Stamp all three pages, then push both commits and the tag together:

```bash
.venv/bin/python -m pipeline.build_build_info
git add data/build_info.json index.html methodology.html episodes.html
git commit -m "Last-updated stamp for the December lock"
.venv/bin/python -m pytest -q
git push origin main --follow-tags
```

Never push a bare content commit. The tag must be public before 17 December
12:00 GMT. Never move it onto the stamp commit.

## 6. Verify and Pages fallback

```bash
git log -1 --format=%cI lock-2026-12
git show lock-2026-12:data/predictions/lock-2026-12.json
gh run list --limit 10
```

Hard-refresh https://jakefoulkes1.github.io/mpc-communication-index/ and check
December's locked card, rationale, probabilities, track-record row and stamp.
Compare the public JSON with the tag.

If after about five minutes tests ran but no Pages deployment was created:

```bash
git commit --allow-empty -m "Trigger Pages rebuild"
.venv/bin/python -m pipeline.build_build_info
git add data/build_info.json index.html methodology.html episodes.html
git commit -m "Last-updated stamp for Pages trigger"
.venv/bin/python -m pytest -q
git push origin main
gh run list --limit 10
```

Report the tag timestamp, m0, Jake's distributions, live checks and
deviations. Outcome scoring is a separate task after 17 December.
