Author: ai/question-coach

# 02 Questions: Coach Feedback

Scope: feedback on `02_questions.md` only. No question wording is rewritten; the directions below are for the human to turn into wording. Facts come from `00_brief.md` and `01_research.md`. Where I give a number of my own, the arithmetic is shown and marked as an illustration.

## Cross-cutting points (apply to all three)

- Brief vs questions drift. The brief asks where "rider incentives" could rebalance stations (Q2) and where e-bike demand is highest for "charging stations" (Q3). 02 turns these into truck rebalancing and new station siting. Say why the decision changed, or return to the brief's decision.
- Post-hoc thresholds. You disclosed that notebook exploration shaped Q1 and Q2. A cheap fix is a time split: set the rule on one period (for example 2023-10 to 2025-06) and check whether the same list appears in a later period. This also tests stability.
- Time grain. Times are rounded to the nearest hour (01 section 5A). Any window or day-count rule must be read through that rounding.
- Station identity over 37 files with different layouts. No question states how a station is matched across files (ID, name, relocation, rename). A wrong match creates false "new" or "closed" stations, which hits Q1 directly.
- Data licence not yet read (01 open item). This is a publication risk, not a question issue, but it should be done before 03.

---

## Q1 Low-utilization stations

1. Ambiguity
- "Cost per trip" looks like a cost metric, but you have no cost data. Because the rule is "at least 3x the median" and the fixed cost is the same for every station, the rule reduces to "trips at most one third of the median trips". The cost is decorative. Name it honestly as a usage rule, or bring in real cost differences.
- "Active month" is undefined (any trip? a minimum count?). "Scaled to a year" from active months mixes seasonality: a station active only in summer looks busier than one active in winter.
- "Removal candidate" vs "move fixed costs to stations with more demand" are different actions (close, relocate, shrink). The decision text implies relocation, but nothing in the data says where unserved demand is.
- "Trips per station = departures + returns" counts one trip twice across the network. That is fine for ranking, but say it.

2. Measurability
- Same fixed cost for all stations is likely false (station size, dock count, rent, maintenance). Dock capacity is not in the data, so big and small stations are not comparable. A proxy is a within-station ratio (recent trips vs its own history), or trips per the station's maximum observed same-hour activity.
- Low trips may come from supply problems (often empty or full), not low demand. This cannot be seen directly (brief constraints).
- Neighbouring-station substitution needs coordinates, which you do not have yet.

3. Hidden assumptions
- Station cost is equal and fixed, and removing a station saves it.
- Low use now means low use later (no trend check). New stations still ramping up are partly guarded by the 12-month rule, but declining stations are not.
- A station has no network value beyond its own trips (feeder to other stations, coverage, equity, contract or sponsor expectations).
- The median-based threshold is meaningful. The usage distribution is almost surely right-skewed, so some stations will always sit far below the median. The hypothesis "some stations have at least 3x" is then nearly certain to be true and cannot fail, and the "if none meet it, keep all" branch is practically unreachable.
- The reasoning for 3x ("2x could be normal variation") has no evidence behind it.

4. Sharper directions
- Compare each station with its own history (trend, last 12 months vs earlier) and with a comparable group (same area or similar volume), not only with the network median.
- Show the whole distribution and where natural breaks occur, plus a sensitivity check like Q2's, instead of one cut.
- Separate "chronically low and flat" from "declining" from "recently opened".
- Use the time split (above) to see whether the list is stable.
- Put the decision on recent data (last 12 months) and use the earlier months for stability only.

5. Decision link
- The answer changes the ops review list: close, relocate, or keep. For it to matter, the output should say how many stations are on the list and what share of network trips they carry. If they carry very little, removal saves cost with little service loss. If the list is long, the review is not a short list.

---

## Q2 Commute imbalance and truck rebalancing

1. Ambiguity
- "3 of 4 weekdays" is unclear. A week has 5 weekdays, and the data spans about 37 months. Is it 75% of all weekdays, or a window of four chosen days? The sensitivity set "1 of 2 and 4 of 5" suggests a fraction, but then say it as a share. Also, 1 of 2 (50%) is a coin flip and cannot be called "chronic".
- "Consistently" and "chronic" need one definition. Are zero-net days counted as against, for, or neutral?
- "By how many" mixes average per day with total per window. Define the unit.
- Window 07:00-08:59: with times rounded to the nearest hour, the 07:00 bin holds trips from about 06:30 and the 08:00 bin holds trips until about 08:29, so the window really covers about 06:30-09:29 (rounding direction should be confirmed in the data). Departure and return are rounded separately, so a trip can shift windows.

2. Measurability
- Net change (returns minus departures) is not shortage or surplus. A station that loses 3 bikes in the morning may hold 20 bikes (no problem) or 4 (problem). Without dock capacity or inventory this cannot be told. Proxies: running cumulative net within a day (how far it falls before reversing), net as a share of the station's own volume, and whether the evening window reverses the morning.
- Overnight, the operator moves bikes, and those trips are removed from the data. So the day's starting stock is unknown. You may assume reset each morning, but state it.
- Commuters are identified only by time of day (membership missing in some months), so leisure trips mix in, more in summer.
- Stopover trips (bikes locked off-station) may lack a return station and are dropped. This can bias stations near popular stopover places.

3. Hidden assumptions
- A morning drain that refills in the evening needs no truck. Commute-hour trucking is only useful if the imbalance does not reverse by itself and stock actually hits zero or full.
- The pattern is stable across 3 years and four seasons. Station additions, hybrid work and weather can change flows. A 37-month average can hide a pattern that exists only in summer or only in the last year.
- Trucks can serve the list: the number of stations and bikes per window is feasible. Truck capacity and routes are unknown, and the pairing of a drop-off with a pick-up needs distance, which needs coordinates.
- Hypothesis "at least one shortage and one surplus station per window" is close to true by construction. Trips move bikes from somewhere to somewhere, so if some stations lose bikes others gain them (net sums to about zero across the network, apart from dropped trips). Passing this test says little. The informative questions are how concentrated the imbalance is (how many stations carry most of it), how large it is in bikes per window, and whether the same stations repeat across seasons and years.
- A surplus station is also a candidate for dock expansion. Net inflow does not show full docks; this flag is unsupported without capacity.

4. Sharper directions
- Compare morning and evening for the same station to separate "self-correcting" from "one-way" stations.
- Compare periods (by season and by year) to see which stations stay on the list.
- Express the size per station relative to its own volume, and report the list length and total bikes to move, so feasibility can be judged.
- For the sensitivity check, report overlap between lists (how many stations stay on the list across settings), not just list size.
- Consider whether the decision is truck routing or rider incentives (the brief's wording). They need different outputs (incentives need where and when, trucks need pairs and volumes).

5. Decision link
- It decides which stations go on the weekday commute truck list, and possibly where to place incentives or add docks. It changes the decision only if it shows a short, stable list that carries most of the imbalance. If the imbalance is diffuse or seasonal, the answer should be "do not truck commute hours".

---

## Q3 E-bike demand and new station locations

1. Ambiguity
- Two questions in one: (a) which existing stations have high e-bike share, (b) where should new stations go. They need different data and support different decisions.
- "Location feature" is open, but the hypothesis then picks elevation and distance only. Say so in the question.
- "E-bike charging": it is not confirmed in 01 how Mobi charges e-bikes (at station docks, or battery swaps by staff). The brief and 01 do not say which stations already have charging. Check before building the decision on it.
- "Highest share" vs "highest demand": share and volume are different. A station at 100% e-bike share with 6 departures a day is not a bigger charging need than one at 40% with 60.

2. Measurability
- E-bike share depends on how many e-bikes are available at the station. E-bikes are moved by the operator and ride out first, so a low share is not low demand (you note this) and a high share may also reflect supply, not preference.
- Elevation, coordinates and charging stations are not in the trip data and are all "to be confirmed in 03". 01 did not confirm a source for station coordinates (GBFS is unverified). If these do not exist, parts (b) and the decision rule cannot run. Decide a fallback now.
- The charging list may not exist publicly. The fallback rule ("add charging at high-share stations that do not have it") needs it.
- Time mix: e-bikes started in 2022 and the fleet grew (01: about 600 e-bikes in 2024). A pooled 2023-10 to 2026-10 share mixes a smaller fleet with a larger one. A recent window is more relevant to a new decision.

3. Hidden assumptions
- Riders choose e-bikes to climb. If so, the e-bike share should be high where trips start at the bottom of a hill and go up, not at stations at high elevation. The hypothesis direction (high station = high share) is not obvious. The trip's elevation gain (needs both coordinates) would match the logic better than the station's elevation. Also, a high-elevation station is mostly a place where people arrive by e-bike, so it may need charging for returns.
- Demand where no station exists can be inferred from demand where stations exist. Your limits note that trip data show demand only where stations exist; the rule then asks for areas above median elevation with no station within 500 m. That is a large area (parks, cemeteries, low-density housing included) with no demand evidence. Elevation alone does not make a good new station, since you excluded overall demand drivers on purpose.
- Top 10% is a stable group. With about 260 stations (Rogers, 2026), the group is at most about 26 stations before the 5-trips-per-day filter. Illustration, my arithmetic: if elevation were unrelated, about 13 of 26 would be above the median (standard deviation about 2.5); 2/3 means 18 or more, about 1.8 standard deviations away, so roughly a 1-in-25 chance by luck for one feature. You test two features, and nearby stations share elevation (so the effective sample is smaller). The 2/3 bar is not strong; consider how often a false pass is acceptable.
- Share for low-volume stations is noisy (5 departures a day is still few e-bike trips per month). Check that the top 10% is not just small-sample noise.

4. Sharper directions
- Split into two decisions: (1) charging at existing high-use e-bike stations (answerable with trip data and a charging list), (2) new sites (needs coordinates, elevation, and a demand signal that does not depend on existing stations).
- Rank on e-bike volume and share together, and compare share with the station's trip lengths or direction (uphill vs downhill) rather than elevation level.
- Use the latest 12 months, and check if the group is the same across years.
- If new sites stay in scope, add a demand signal outside the data (for example population or destination density), or limit the proposal to infill near existing high-share stations, where demand is observed.

5. Decision link
- It decides where e-bike charging and new stations go first. Part (a) can change which existing stations get charging. Part (b) as written would produce a large map of candidate areas that cannot be ranked, so it is unlikely to change a decision as is.

---

## Top 3 issues to fix first

1. Q2: net change in a window is not shortage or surplus, the "3 of 4 weekdays" rule is undefined (and the window is blurred by hourly rounding), and the hypothesis is almost true by construction. Define the day-count rule and a testable claim (concentration, size, stability over time, and whether the evening reverses the morning).
2. Q1: the "cost per trip at 3x median" rule is just a trips threshold in disguise, the hypothesis cannot fail on a skewed distribution, and station size, trend and network value are ignored. Make the claim falsifiable and check stability with a time split.
3. Q3: share is confused with volume, the elevation direction is not justified (e-bike use should be linked to uphill trips), it depends on data not confirmed (coordinates, elevation, charging list), and part (b) extrapolates to areas with no stations. Split the question and settle the data fallback before 03.
