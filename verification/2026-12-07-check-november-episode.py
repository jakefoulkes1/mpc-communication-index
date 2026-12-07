"""Check every figure in the November episode against its source. Stops on the first mismatch."""
import hashlib, json, re, subprocess, sys
R = sys.argv[1]
def rd(p): return open(f"{R}/{p}", encoding="utf-8").read()
def git_json(rev, p): return json.loads(subprocess.check_output(["git", "-C", R, "show", f"{rev}:{p}"]))
ep = rd("site/annotations/2026-11-insurance-flipped.md")
mins = rd("data/raw/2026-11-minutes.txt"); smins = rd("data/raw/2026-09-minutes.txt")
lock = json.load(open(f"{R}/data/predictions/lock-2026-11.json"))
lock07 = json.load(open(f"{R}/data/predictions/lock-2026-07.json")); lock09 = json.load(open(f"{R}/data/predictions/lock-2026-09.json"))
idx = json.load(open(f"{R}/data/index.json")); docs = {d["doc_id"]: d for d in idx["documents"]}
dec = rd("DECISIONS.md"); ver = rd("verification/2026-11-03.md")
L_old, L_new = git_json("d438ef4", "data/ladder_v1.json"), git_json("48e2e5b", "data/ladder_v1.json")
I_old, I_new = git_json("d438ef4", "data/inference_v1.json"), git_json("48e2e5b", "data/inference_v1.json")
rows = []
def check(fig, in_episode, source, ok, where):
    assert in_episode in ep, f"not in episode: {in_episode!r}"
    if not ok: sys.exit(f"MISMATCH: {fig} | {where}")
    rows.append((fig, source, where))
sha = hashlib.sha256(mins.encode()).hexdigest()
check("minutes text is the ingested file", "4 November", "data/raw/2026-11-minutes.txt", sha == docs["minutes-2026-11"]["sha256"], f"sha256 {sha[:16]}… = index.json")
check("8–1 to raise to 4%", "eight to one to raise Bank Rate by a quarter point, to 4%", "minutes", "voted by a majority of 8–1 to increase Bank Rate by 0.25 percentage points, to 4%" in mins, "Monetary Policy Summary")
check("Mann half a point", "Catherine Mann preferred half a point", "minutes", "Catherine L Mann preferred a 0.5 percentage point increase" in mins, "para 20; para 22 (to 4.25%)")
inc = [d["doc_id"] for d in idx["documents"] if (d.get("decision") or "").startswith("increase")]
check("first rise since August 2023", "first rise since August 2023", "index.json", inc[-2:] == ["minutes-2023-08", "minutes-2026-11"], "previous increase: minutes-2023-08, to 5.25%")
ids = [d["doc_id"] for d in idx["documents"]]; i = ids.index("minutes-2026-11")
prev = [docs[x]["decision"] for x in ids[i-6:i]]; before = docs[ids[i-7]]["decision"]
check("run of six meetings at 3.75%", "six meetings at 3.75%", "index.json", all(p == "maintain Bank Rate at 3.75%" for p in prev) and "3.75%" in before and before.startswith("reduce"), f"{', '.join(ids[i-6:i])} maintained; {ids[i-7]} cut to 3.75%")
check("no member voted to hold", "No member voted to hold", "minutes", "Eight members (Andrew Bailey, Sarah Breeden, Swati Dhingra, Megan Greene, Clare Lombardelli, Huw Pill, Dave Ramsden and Alan Taylor) voted in favour" in mins, "para 22 (8 for 0.25pp; Mann 0.5pp)")
check("15 working days to 27 October", "fifteen working days to 27 October", "minutes", "over the 15 UK working days ending 27 October" in mins, "para 3")
check("Brent $108, gas 216p", "Brent averaged $108 a barrel and UK gas 216 pence a therm", "minutes", "averaged $108 per barrel and 216 pence per therm" in mins, "para 3")
check("38% / 81% above July Report", "38% and 81% above their levels at the July Report", "minutes", "These were 38% and 81% higher than at the time of the July Monetary Policy Report" in mins, "para 3")
check("CPI 3.5% Sept, ~1pp direct energy", "CPI inflation was 3.5% in September, about a point of it direct energy", "minutes", "In the September UK CPI inflation outturn of 3.5%, direct energy effects had contributed around 1 percentage point" in mins, "para 4")
check("staff ~4½% 2027 Q1, ~5% Q2", "around 4½% in the first quarter of 2027 and around 5% in the second", "minutes", re.search(r"around 4½% in 2027 Q1.*?around 5% in 2027 Q2", mins, re.S) is not None, "para 6 (staff near-term projection, energy prices to 27 October)")
check("'one-for-now' quote", '"one-for-now" insurance hike', "minutes", "risk-management ‘one-for-now’ insurance hike" in mins, "Taylor's statement")
check("p(hike) 89.55%", "p(hike) at 89.55%", "lock-2026-11.json", lock["m0_market_only"]["p_hike"] == 0.8955 and "My probability of a hike is 89.55%, the same as m0" in lock["rationale"], "m0 and rationale")
check("decision Brier 0.0218", "0.0218", "lock-2026-11.json", lock["scores"]["m0_market_only"]["brier_score"] == 0.0218 and round(2*0.1045**2, 4) == 0.0218, "scores.m0; recomputed 0.1045²×2")
check("always-hold 2.0000 now", "scored 2.0000", "lock-2026-11.json", lock["scores"]["always_hold_reference"]["brier_score"] == 2.0, "scores.always_hold_reference")
check("always-hold perfect July and September", "perfect in July and September", "lock-2026-07/09.json", lock07["scores"]["always_hold_reference"]["brier_score"] == 0 and lock09["scores"]["always_hold_reference"]["brier_score"] == 0, "both 0.0")
check("vote bin 5+ at 0.8955", "I put 0.8955 on five or more", "DECISIONS 2026-11-03", "| 5 or more | 0.8955 |" in dec, "pre-registered table")
vb = round(0.005**2 + 0.025**2 + 0.0745**2 + (1-0.8955)**2, 4)
check("vote Brier 0.0171", "Brier 0.0171", "recomputed", vb == 0.0171 and "**0.0171**" in dec, "0.005²+0.025²+0.0745²+0.1045²; DECISIONS 2026-11-24")
check("September vote Brier 0.3400", "September's 0.3400", "DECISIONS 2026-10-04", "**0.3400**" in dec and round(0.5**2+0.1**2+0.2**2+0.2**2, 4) == 0.34, "recomputed")
check("vacancies −21,000 to 691,000", "down 21,000 to 691,000", "lock + verification/2026-11-03.md", "vacancies fell by 21,000 to 691,000" in lock["rationale"] and "Down 21,000 to 691,000" in ver, "ONS, 20 October; July–September vs April–June")
m = docs["minutes-2026-11"]
check("index 1.4286; 7 hits, 5 hawkish", "The index read 1.4286", "index.json", m["abg_net_index"] == 1.4286 and (m["abg_hawk"], m["abg_dove"]) == (5, 2), "abg_hawk 5, abg_dove 2")
tr = [docs[x]["abg_net_index"] for x in ids[i-4:i]]
check("trailing mean 1.1786", "1.1786 mean of the four documents before it", "index.json", round(sum(tr)/4, 4) == 1.1786, f"mean of {', '.join(ids[i-4:i])}")
check("three fewer hawkish read neutral", "three fewer hawkish hits would read neutral", "arithmetic", 2*2/(2+2) == 1.0, "2 hawkish, 2 dovish = 1.0")
hs, hl = L_old["headline_scores_scheduled_only"], L_new["headline_scores_scheduled_only"]
check("63 scheduled meetings", "At 63 scheduled meetings", "ladder_v1.json @48e2e5b", L_new["n_scheduled"] == 63, "n_scheduled")
check("L3 skill −0.6250 → −0.6285", "L3 skill moved from −0.6250 to −0.6285", "ladder_v1.json d438ef4 → 48e2e5b", (hs["L3"]["skill_vs_l1"], hl["L3"]["skill_vs_l1"]) == (-0.625, -0.6285), "headline_scores_scheduled_only.L3")
f0, f1 = I_old["full_sample"], I_new["full_sample"]
check("Spec 3 p 0.0375 → 0.0390", "Spec 3 from p = 0.0375 to 0.0390", "inference_v1.json d438ef4 → 48e2e5b", (f0["spec3_surprise_on_lagged_index"]["coefficients"]["lagged_index"]["p"], f1["spec3_surprise_on_lagged_index"]["coefficients"]["lagged_index"]["p"]) == (0.0375, 0.039), "full_sample, lagged_index p")
k = "spec3_surprise_on_lagged_index_and_skew"
check("skew variant 0.0477 → 0.0486", "went from 0.0477 to 0.0486", "inference_v1.json d438ef4 → 48e2e5b", (f0[k]["coefficients"]["lagged_index"]["p"], f1[k]["coefficients"]["lagged_index"]["p"]) == (0.0477, 0.0486), "full_sample, skew-controlled, lagged_index p")
check("September called it one meeting from losing significance", "one meeting from losing significance", "2026-09 episode", "one meeting from losing significance at 5%" in rd("site/annotations/2026-09-the-lexicon-caught-it-anyway.md"), "section 4")
check("full sample from January 2019", "full sample from January 2019", "DECISIONS 2026-11-02", "run over the full sample from January 2019" in dec, "protocol")
check("lock 16 December", "16 December lock", "DECISIONS 2026-12-07", "**Wednesday 16 December 2026**" in dec, "lock-date entry")
check("7 of 9 directions", "Seven of nine directions were right", "lock rationale vs minutes", "Bailey, Lombardelli, Breeden and Ramsden join Greene, Mann and Pill, with Dhingra and Taylor holding" in lock["rationale"], "called 7 to raise, all 9 raised")

# --- statements: each paraphrase in the episode anchored to the source sentence it rests on ---
def stmt(claim, in_episode, anchor, text, where):
    assert in_episode in ep, f"not in episode: {in_episode!r}"
    if anchor not in text: sys.exit(f"MISMATCH (statement): {claim} | {anchor!r}")
    rows.append((claim, "minutes" if text is mins else "September minutes" if text is smins else "lock rationale", where))
stmt("little sign of indirect effects", "little sign of indirect effects", "There had been little sign so far of indirect effects", mins, "para 4")
stmt("limited evidence of second-round effects", "limited evidence of second-round effects", "there was still limited evidence to date of second-round effects", mins, "para 7")
stmt("the eight: evidence limited, would build over time", "evidence would build over time", "although evidence of second-round effects had been limited, the availability of evidence would increase over time", mins, "para 19")
stmt("Greene expects further rises", "Greene and Pill expect further rises", "Additional hikes will likely be required going forward", mins, "Greene")
stmt("Pill expects further rises", "Greene and Pill expect further rises", "is likely to require more policy tightening, including in the near term", mins, "Pill")
stmt("Lombardelli: likely case for another soon", "Lombardelli sees a likely case for another soon", "there is likely to be a case for a further increase in rates in the near term", mins, "Lombardelli")
stmt("Bailey can see the argument", "Bailey can see the argument for one", "I can see the argument for a further increase in rates", mins, "Bailey")
stmt("Breeden: meeting by meeting", "Breeden and Ramsden will take each meeting as it comes", "I will continue to assess the balance of risks at each meeting", mins, "Breeden")
stmt("Ramsden: meeting by meeting", "Breeden and Ramsden will take each meeting as it comes", "I will continue to assess the evidence at each meeting", mins, "Ramsden")
stmt("Taylor would not rule out a cut", "would not rule out a cut next", "The next move could be up, down, or sideways", mins, "Taylor")
stmt("Dhingra: insurance, conditions for higher for long", "Dhingra also called hers insurance", "provides additional insurance against upside risks", mins, "Dhingra")
stmt("Dhingra: conditions for holding higher for long", "conditions attached to keeping Bank Rate higher for long", "To support maintaining Bank Rate at a higher level for an extended period, I would need to see", mins, "Dhingra")
stmt("rationale: case for waiting", "falling vacancies", "Against that, vacancies fell by 21,000 to 691,000 and firms’ wage expectations have not risen", lock["rationale"], "lock rationale, para 4")
stmt("September Taylor: evidence of propagation, not energy ticks", "not on every move in energy prices", "policy should respond to evidence of propagation rather than mechanically to volatile ticks in headline energy prices", smins, "Taylor")
stmt("September Taylor: burden of proof", "the burden of proof sat with that evidence", "the burden of proof resting on clear evidence that second-round effects are en route", smins, "Taylor")
stmt("September Dhingra: clearer read on scale of shock", "clearer read on how large and lasting the shock would be", "waiting for a clearer read on the durable scale of the shock", smins, "Dhingra")
stmt("September Dhingra: avoid pre-emptive tightening", "before tightening pre-emptively", "avoiding pre-emptive tightening before there is greater clarity on first-round effects", smins, "Dhingra")
stmt("November Taylor: lacks evidence", "neither had the evidence, and Taylor says so", "We lack evidence of second-round effects", mins, "Taylor")
stmt("November Taylor: two conditions, first failed", "no shock this large, and no sign of second-round effects", "The case for holding rested on avoiding such a shock and seeing no sign of second-round effects. The first condition has now failed.", mins, "Taylor")
stmt("November Taylor: shock about doubled the impulse", "about doubled the push on inflation", "roughly doubled the inflationary impulse", mins, "Taylor")
stmt("November Dhingra: late or weak pass-through", "whether pass-through is late or weak", "we cannot yet distinguish between delayed pass-through and weaker pass-through", mins, "Dhingra")
stmt("September: existing stance as insurance (Taylor)", "both described the existing stance as insurance", "These conditions provide meaningful insurance", smins, "Taylor")
stmt("September: existing stance as insurance (Dhingra)", "both described the existing stance as insurance", "Several factors provide insurance against such effects building imminently", smins, "Dhingra")
# lexicon hit locations
lines = mins.split("\n"); members = ["Andrew Bailey","Sarah Breeden","Swati Dhingra","Megan Greene","Clare Lombardelli","Huw Pill","Dave Ramsden","Alan Taylor","Catherine L Mann"]
lab, cur = [], "pre"
for l in lines:
    m_ = re.match(r"^(\d{1,2}): ", l)
    if m_: cur = "para " + m_.group(1)
    if l.strip() in members: cur = "member: " + l.strip()
    lab.append(cur)
hits = []
for pair, sign in [("higher prices","H"),("high inflation","H"),("stronger inflationary","H"),("low inflation","D"),("weaker inflation","D")]:
    a, b = pair.split()
    for k, l in enumerate(lines):
        for _ in re.finditer(rf"\b{a}[\s\-]+{b}\b", l.lower()): hits.append((pair, sign, lab[k]))
coll = [h for h in hits if h[2].startswith("para")]; memb = [h for h in hits if h[2].startswith("member")]
ok = len(hits) == 7 and len(coll) == 3 and all(h[1] == "H" for h in coll) and sum(h[1]=="H" for h in memb) == 2 and sum(h[1]=="D" for h in memb) == 2
check("hits: 3 collective, all hawkish; 4 in statements netting to zero", "Three sit in the Committee's collective paragraphs, all hawkish", "minutes + abg_2012 pairs", ok, "; ".join(f"{h[0]} ({h[1]}) {h[2]}" for h in hits))
print(len(rows), "figures and statements checked, 0 mismatches")
for r in rows: print(" | ".join(r))
