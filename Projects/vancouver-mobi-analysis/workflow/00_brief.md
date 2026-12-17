Author: human
Status: final

# 00 Brief

## Chosen company and why
Mobi by Rogers, the public bike share in Vancouver. I wanted to analyze a Vancouver topic,
and while looking around I noticed Mobi, a company I often saw when I was in the city.
It also publishes monthly trip files, so I can work with real, recent trips.

## What I found myself (links and notes)
1. Financial Sustainability and Operating Costs

Business context: Mobi's revenue comes mainly from rider fees (memberships and trip charges) and corporate sponsorship (Rogers). The City of Vancouver provided a $5 million fee for the launch and first five years of operation (2016). In a 2024 interview, Mobi said that running a station-based bike share is challenging without grants and public subsidies.

Recent developments (2026): Mobi passed 8.8 million cumulative trips since its 2016 launch. Its operating agreement with the City of Vancouver was extended to December 31, 2031, and Rogers' sponsorship was renewed through 2029.

Sources:
- [Our Community Bikes – The Future of Vancouver's Public Bike Share](https://ourcommunitybikes.org/2024/12/29/the-future-of-vancouvers-public-bike-share-ocb-talks-to-mobi-by-rogers/)
- [Rogers – Mobi by Rogers Renewed Through 2029](https://about.rogers.com/news/mobi-by-rogers-renewed-through-2029-bringing-more-rides-more-access-and-more-ways-to-explore-vancouver/)
- [City of Vancouver – Public Bike Share System](https://vancouver.ca/streets-transportation/public-bike-share-system.aspx)
- [Daily Hive – Vancouver Mobi Bike Share Contract Extension](https://dailyhive.com/vancouver/vancouver-mobi-bike-share-contract-extension)

2. E-bikes

Business context: Mobi introduced e-bikes in 2022. The system has 2,600 bikes, including e-bikes, and more than 260 stations across Vancouver and UBC. A 2024 interview described about 600 e-bikes. Vancouver's hilly terrain may make e-bikes more attractive on some routes, so where e-bike demand is high matters for planning charging stations.

Sources:
- [Rogers – Mobi by Rogers Renewed Through 2029](https://about.rogers.com/news/mobi-by-rogers-renewed-through-2029-bringing-more-rides-more-access-and-more-ways-to-explore-vancouver/)
- [Our Community Bikes – The Future of Vancouver's Public Bike Share](https://ourcommunitybikes.org/2024/12/29/the-future-of-vancouvers-public-bike-share-ocb-talks-to-mobi-by-rogers/)

3. Station Imbalances (Clumping) and Rebalancing Inefficiency

Business context: Bike-share systems commonly experience imbalances in bike distribution across stations.

During commuting hours, downhill stations in downtown and waterfront areas may become full, while uphill residential areas and locations around UBC may experience a shortage of available bikes.

These imbalances can result in stock-outs at some stations and full docks at others, potentially reducing service availability and requiring operational rebalancing.

Industry examples: Bike Share Toronto reportedly uses trucks and vans to redistribute bikes overnight. Montreal's BIXI has introduced demand prediction and user incentives, including reward points for returning bikes to stations that need them.

Sources:
- [Be Giant – Bike Share Canada: Solutions for Growth](https://www.begiant.ca/stories/ideas/bike-share-canada-solutions-growth)

4. Municipal Boundaries and Regional Connectivity

Business context: Bike-share services across Metro Vancouver are fragmented across municipal boundaries. Mobi operates within Vancouver and UBC, and does not connect directly with neighbouring municipalities such as Burnaby and North Vancouver.

Recent developments (2026): After a regional forum titled The Bike Share Dilemma, Vancouver City Council reportedly approved a motion to develop a regional bike-share growth strategy. The City selected Lime rather than Mobi as its e-scooter provider.

Sources:
- [Hub Cycling – Bike Share Dilemma](https://hubcycling.ca/about-us/news/bike-share-dilemma-why-metro-vancouver-needs-regional-bike-share-system)
- [Be Giant – Bike Share Canada: Solutions for Growth](https://www.begiant.ca/stories/ideas/bike-share-canada-solutions-growth)
- [Reddit – Mobi's Contract Renewed for 5 Years](https://www.reddit.com/r/vancouvercycling/comments/1ty0usu/mobis_contract_renewed_for_5_years/)

Data Source

I downloaded monthly Mobi trip data directly from the official Mobi website.
- [Mobi – System Data](https://www.mobibikes.ca/en/system-data)
Coverage: October 2023 to October 2026
Total files: 37 monthly files

## What I am initially curious about

Low-Utilization Stations: Which stations have consistently low usage and could potentially be consolidated or removed to improve operational efficiency?

Commute Imbalance: Which stations consistently gain or lose bikes during weekday commute hours, and where could rider incentives help rebalance them?

E-bike Charging: Where is e-bike demand highest, and which locations should get new charging stations first?

## Constraints
- As-of date: 2026-11-25.
- Data: trip-level only (departure and return time and station, bike type, distance,
  duration). There is no station coordinates, dock capacity or bike inventory, so
  stock-outs and full docks cannot be observed directly. There is also no cost or price
  data.
- The 37 files have different column names and layouts (for example `Electric` vs
  `Electric bike`, stopovers vs bike locks, temperature in `C` vs `°C`), and the datetime
  format differs by file. Only 8 columns exist in all files. Membership type is missing in
  some months, so commuters can only be told apart by time of day.
- The 37 files cover 37 months (2023-10 to 2026-10), not 36.
- I explored the data first in notebooks/test.ipynb. Some thresholds were set after
  seeing results; this is recorded in 02.
- The raw files will not be committed or published. Only aggregated results will be shared.
