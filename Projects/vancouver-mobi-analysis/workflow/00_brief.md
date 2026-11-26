Author: human
Status: draft

# 00 Brief

## Chosen company and why
Mobi by Rogers, the public bike share in Vancouver. I wanted to analyze a Vancouver topic,
and while looking around I noticed Mobi, a company I often saw when I was in the city.
It also publishes monthly trip files, so I can work with real, recent trips.

## What I found myself (links and notes)
1. Financial Sustainability and Operating Costs

Business context: Unlike many other public bike-share systems in North America, Mobi operates without direct government subsidies. Its revenue comes primarily from rider fees (memberships and trip charges) and corporate sponsorships (Rogers and Simplii Financial).

Mobi reportedly pays the City of Vancouver approximately $400K annually in road-use fees for its docking stations. It also spends approximately $500K annually on its Community Pass discount program for low-income residents and seniors.

Recent developments (August–October 2026): Mobi celebrated its 10th anniversary, reaching 8.8 million cumulative trips. Its operating contract with the City of Vancouver was extended to the end of 2031, while Rogers' sponsorship was extended through 2029.

CEO Mia Kohout has highlighted the challenge of maintaining affordable prices while funding operations and infrastructure expansion without government subsidies.

Sources:
- [Our Community Bikes – The Future of Vancouver's Public Bike Share](https://ourcommunitybikes.org/2024/12/29/the-future-of-vancouvers-public-bike-share-ocb-talks-to-mobi-by-rogers/)
- [Rogers – Mobi by Rogers Renewed Through 2029](https://about.rogers.com/news/mobi-by-rogers-renewed-through-2029-bringing-more-rides-more-access-and-more-ways-to-explore-vancouver/)
- [Cream Canada – Vancouver Mobi Bike Share](https://creamcanada.ca/vancouver-mobi-bike-share/)
- [Daily Hive – Vancouver Mobi Bike Share Contract Extension](https://dailyhive.com/vancouver/vancouver-mobi-bike-share-contract-extension)
- [Daily Hive – Mobi by Rogers Naming Rights and Sponsorship Agreement](https://dailyhive.com/vancouver/mobi-rogers-vancouver-bike-share-naming-rights-sponsorship-agreement)

2. Growing E-bike Demand and Infrastructure Gaps

Business context: Since introducing e-bikes in 2022, Mobi has recorded more than 1.1 million e-bike trips. E-bikes reportedly have almost twice the utilization rate of classic bikes.

Mobi operates approximately 2,600 bikes, including around 600 e-bikes. However, only approximately 36 of its 260+ stations support e-bike charging.

Recent developments (2025–2026): In September 2025, Simplii Financial became the exclusive e-bike sponsor, supporting the renewal of approximately 600 e-bikes and 36 e-bike stations.

Charging-enabled stations represent only around 14% of the total network. This creates a potential infrastructure gap, particularly given Vancouver's hilly terrain and the growing demand for electric bikes.

Sources:
- [City of Vancouver – Public Bike Share System](https://vancouver.ca/streets-transportation/public-bike-share-system.aspx)
- [Rogers – Mobi by Rogers Renewed Through 2029](https://about.rogers.com/news/mobi-by-rogers-renewed-through-2029-bringing-more-rides-more-access-and-more-ways-to-explore-vancouver/)

3. Station Imbalances (Clumping) and Rebalancing Inefficiency

Business context: Bike-share systems commonly experience imbalances in bike distribution across stations.

During commuting hours, downhill stations in downtown and waterfront areas may become full, while uphill residential areas and locations around UBC may experience a shortage of available bikes.

These imbalances can result in stock-outs at some stations and full docks at others, potentially reducing service availability and requiring operational rebalancing.

Industry examples (2026): Bike Share Toronto reportedly uses trucks and vans to redistribute bikes overnight. Montreal's BIXI has introduced demand prediction and user incentives, including reward points for returning bikes to stations that need them.

These examples suggest opportunities for data-driven rebalancing strategies that could reduce manual redistribution efforts and improve station availability.

Sources:
- [Be Giant – Bike Share Canada: Solutions for Growth](https://www.begiant.ca/stories/ideas/bike-share-canada-solutions-growth)

4. Municipal Boundaries and Regional Connectivity

Business context: Bike-share services across Metro Vancouver are fragmented across municipal boundaries.

Mobi primarily operates within Vancouver, including its expansion to the UBC campus in 2023. However, its network does not connect directly with neighbouring municipalities such as Burnaby and North Vancouver, where other bike-share operators provide services.

Recent developments (February 2026): Following a regional discussion forum titled The Bike Share Dilemma, involving representatives from TransLink, Mobi, and North Vancouver, Vancouver City Council reportedly approved a motion to develop a regional bike-share growth strategy.

The City of Vancouver also selected Lime rather than Mobi as its e-scooter service provider. This highlights potential competition in the broader shared mobility market and the importance of connections with public transit.

Sources:
- [Hub Cycling – Bike Share Dilemma: Why Metro Vancouver Needs a Regional Bike Share System](https://hubcycling.ca/about-us/news/bike-share-dilemma-why-metro-vancouver-needs-regional-bike-share-system)
- [Be Giant – Bike Share Canada: Solutions for Growth](https://www.begiant.ca/stories/ideas/bike-share-canada-solutions-growth)
- [Daily Hive – Vancouver Mobi Bike Share Contract Extension](https://dailyhive.com/vancouver/vancouver-mobi-bike-share-contract-extension)
- [Reddit – Mobi's Contract Renewed for 5 Years](https://www.reddit.com/r/vancouvercycling/comments/1ty0usu/mobis_contract_renewed_for_5_years/)

Data Source

I downloaded monthly Mobi trip data directly from the official Mobi website.
- [Mobi – System Data](https://www.mobibikes.ca/en/system-data)
Coverage: October 2023 to October 2026
Total files: 37 monthly files

## What I am initially curious about

Low-Utilization Stations: Which stations have consistently low usage and could potentially be consolidated or removed to improve operational efficiency?

High-Demand Routes: Which station-to-station trip pairs have the highest usage, and what patterns can be identified in the most frequently travelled connections?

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
- The story says 36 months of data, but the files cover 37 months (2023-10 to 2026-10).
- The raw files will not be committed or published. Only aggregated results will be shared.
