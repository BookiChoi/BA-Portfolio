Author: human
Status: ready-for-coach

# 02 Business Questions

## Q1 Low-utilization stations

### Decision to be made
Mobi's operations team decides which stations to remove, so that fixed station costs can be moved to stations with more demand.

### Question
Between 2023-10 and 2026-10, which stations have a cost per trip high enough to make them candidates for removal?

### Hypothesis
Some stations have a fixed cost per trip at least 3 times the network median.

### Metric
- Trips per station = departures + returns, per active month, scaled to a year.
- Cost per trip = assumed annual fixed cost per station / annual trips.
- Stations active fewer than 12 months are excluded.
- The fixed cost is an assumption (no cost data). Because the rule compares each station to the median, the station ranking does not depend on the assumed amount.

### Data needed
Trip-level data (one row = one trip): departure and return station, departure time. 37 monthly files, 2023-10 to 2026-10. Operations-only locations and trips with no station number are excluded.

### Decision rule
If a station's cost per trip is at least 3x the network median, put it on the removal review list. If no station meets this, keep all stations and do not recommend removal.
Why 3x: 2x could be normal variation between stations; 3x or more is a clear inefficiency worth an operations review.
For readability, the result will also show each candidate's trips per day.

### Note on how this rule was set
I explored the data first in notebooks/test.ipynb. There I used a different rule (bottom 20% monthly + under 5 trips/day), and changed the daily cutoff from 3 to 5 after seeing results. This cost-per-trip rule is written after that exploration, so it is not blind to the data.

---

## Q2 Commute imbalance and truck rebalancing

### Decision to be made
Mobi's operations team decides which stations to include in weekday commute truck rebalancing: where to drop bikes (shortage stations) and where to pick them up (surplus stations).

### Question
During weekday commute hours, which stations consistently lose bikes and which consistently gain bikes, and by how many?

### Hypothesis
Under the base rule, each commute window (morning and evening) has at least one chronic shortage station and at least one chronic surplus station, so trucks can move bikes between them.

### Metric
- Windows: weekday mornings 07:00-08:59 and evenings 16:00-17:59. BC statutory holidays are excluded.
- Net change per station, per day, per window = returns - departures. Days with no trips count as 0, only between the station's first and last active day.
- Consistency = share of weekdays with net change in the same direction.
- Size = average net change per day in that window.

### Data needed
Trip-level data (one row = one trip): departure and return station, departure and return time. Only trips with both station numbers. 37 monthly files, 2023-10 to 2026-10.

### Decision rule
Base rule: a station is a chronic shortage (or surplus) station in a window if its net change is negative (or positive) on at least 3 of 4 weekdays, and the average net change is at least 3 bikes.
- Shortage stations go on the truck drop-off list; surplus stations go on the pick-up list. Surplus stations are also flagged for a dock expansion review.
- Stations that also meet the strict rule (at least 5 bikes) are "clear targets"; stations that meet only the base rule are "review targets".
- If no station meets the base rule in a window, do not recommend truck rebalancing for that window.

Sensitivity check (set before results): also count stations at 2 and 5 bikes, and at 1 of 2 and 4 of 5 weekdays, and report how the list changes.

Why these values: I found no industry benchmark, so the base values are my judgment. 3 of 4 days means the pattern holds on most days, not by chance. 3 bikes over two hours means several riders find no bike, which is worth a truck trip. The sensitivity check shows whether the result depends on these choices.

### Limits
- No dock capacity or bike inventory data, so full or empty docks cannot be observed directly. Net change is a proxy.
- The public data does not include the operator's own rebalancing moves.
- Trip times are recorded by the hour in most months.

### Note on how this rule was set
In notebooks/test.ipynb I used 1 bike and a 0.5 lean score, chosen after seeing the distribution. The 3-bike base rule and the sensitivity check were set before seeing results at those values.

---

## Q3 E-bike demand and new station locations

### Decision to be made
Mobi's operations team decides where to add new stations with e-bike charging.

### Question
(a) Which stations have the highest share of e-bike trips? (b) Do these stations share a location feature that other stations do not, and where else in Vancouver does that feature exist without a station?

### Hypothesis
Main: stations with a high e-bike share are at a higher elevation than other stations.
Supporting: they are also farther from the nearest other station (at the edge of the network).
I do not test transit access, population density, or nearness to UBC/downtown, because these likely raise demand for all bikes, not e-bikes in particular.

### Metric
- E-bike share = e-bike departures / all departures, per station, 2023-10 to 2026-10.
- Only stations with at least 5 departures per day on average.
- High e-bike share group = top 10% of those stations by e-bike share.
- Elevation and distance to the nearest station come from public data (to be confirmed in 03).

### Data needed
- Trip-level data (one row = one trip): departure station, is_electric. 37 monthly files.
- Station coordinates, elevation data for Vancouver, and a list of stations that already have e-bike charging (to be confirmed in 03).

### Decision rule
- Elevation is a shared feature if at least 2/3 of the high e-bike share group is above the median elevation of all stations. The same test applies to distance to the nearest station.
- If elevation is a shared feature, propose as new station candidates the areas above the median station elevation that have no station within 500 m.
- If no feature passes, do not propose new locations. Instead, recommend adding charging at the high e-bike share stations that do not have it yet.

Why these values: 5 trips/day keeps most stations while keeping the share stable; the median station has about 9 departures/day. Top 10% is enough stations to compare but small enough to be distinct. 2/3 means a clear majority, not a coin flip. 500 m is my judgment of a short walk to a station.

### Limits
- Stations with few e-bikes available may show a low e-bike share even if riders want e-bikes. A high share is a strong signal; a low share is not proof of low demand.
- Trip data shows demand only where stations exist.