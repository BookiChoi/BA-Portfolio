Author: ai/researcher

# 01 Research: Mobi by Rogers (Vancouver)

Research date: 2026-12-18. Brief as-of date: 2026-11-25. Business questions are not proposed here; they are the human's job.

## 1. Company context
- Mobi by Rogers is Vancouver's public, station-based bike share (launched 2016). Rogers is the title sponsor.
- Rogers press release (2026-09-15): more than 8.8 million cumulative trips, 2,600 bikes including e-bikes, more than 260 stations across Vancouver and UBC; sponsorship runs three years, 2027 to 2029. [Rogers](https://about.rogers.com/news/mobi-by-rogers-renewed-through-2029-bringing-more-rides-more-access-and-more-ways-to-explore-vancouver/)
- Our Community Bikes interview (2024-12-29): about 600 e-bikes plus about 2,000 classic bikes at 250+ stations; e-bikes since 2022; system grew from 24 stations / 250 bikes; ridership revenue pays for operations and capital growth, which keeps prices hard to lower; Community Pass costs $20/year. [OCB](https://ourcommunitybikes.org/2024/12/29/the-future-of-vancouvers-public-bike-share-ocb-talks-to-mobi-by-rogers/)
- Mobi operates under a City of Vancouver agreement. The City's page (https://vancouver.ca/streets-transportation/public-bike-share-system.aspx) returned HTTP 403 to me, so it was NOT verified.

## 2. Recent news (paraphrased)
- 2026-08-27: Daily Hive reports the City agreed a second five-year extension, effective start of 2027 to 2031-12-31; one further extension option remains. Terms and council vote date not found. [Daily Hive](https://dailyhive.com/vancouver/vancouver-mobi-bike-share-contract-extension) (page 403 on direct fetch; content seen via search summary only).
- 2026-09-15: Rogers sponsorship renewed through 2029 (see above).
- 2026-02-03: HUB Cycling held the film and panel "The Bike Share Dilemma" (panel included Mobi's CEO, TransLink's CEO); argues for regional integration across municipal boundaries. Vancouver later passed a motion to draft a bike share growth strategy and advocate for regional coordination and funding. [HUB Cycling](https://hubcycling.ca/about-us/news/bike-share-dilemma-why-metro-vancouver-needs-regional-bike-share-system)
- Lime was chosen as Vancouver's e-scooter operator (2024). [City of Vancouver](https://vancouver.ca/news-calendar/city-selects-lime-technology-for-shared-e-scooter-system-july-2024.aspx) (listed in search results, not fetched). The brief places this under 2026 developments; the City URL is dated July 2024, so the date in the brief may need checking.

## 3. Points in the brief that conflict or could not be verified
- Brief says the City provided a $5M fee for launch and first five years (2016). I did not find a source for this. Be Giant (below) says Mobi receives no city subsidies; OCB says it relies on grants and public subsidies. These sources disagree with each other, so treat funding claims as unverified.
- E-bike count: OCB and Be Giant say about 600 e-bikes (2024 and later article); Rogers 2026 gives no split. A current e-bike share is not confirmed.
- Reddit link in the brief is a community post, not a primary source; not fetched.
- Brief says "Mobi's operating agreement extended to 2031": supported by Daily Hive only (secondary).

## 4. Industry background
- Be Giant (article undated in my fetch): Toronto rebalances with a late-night van; BIXI Montreal gives members points and perks for moving bikes from crowded to empty stations, uses AI to anticipate clumping, and uses bike valets at peak; Hamilton gives "return a bike" credits; article calls Mobi a "unicorn" station-based system without city subsidy, with annual membership up to $169. [Be Giant](https://www.begiant.ca/stories/ideas/bike-share-canada-solutions-growth)
- UBC sustainability report on the shared micromobility ecosystem in Vancouver (2025) may offer context; not read. [UBC PDF](https://www.sustain.ubc.ca/sites/default/files/2025-045_Shared%20Micromobility%20Ecosystem%20Vancouver_Ghane.pdf)

## 5. Candidate datasets

### A. Mobi System Data (primary; already downloaded by the human)
- URL: https://www.mobibikes.ca/en/system-data (fetched 2026-12-18)
- Content: monthly trip files; 2017 is one combined file, then one file per month from 2018-01. The page says data goes through November 2026 (the human's coverage ends 2026-10, as of 2026-11-25).
- License: governed by a "Data License Agreement" (PDF linked from the page). Terms are not summarized on the page and I did not read the PDF. ACTION for the human/03 stage: read it before publishing anything, especially the redistribution clause. The brief already plans to publish aggregates only.
- Size: human reports 37 files (2023-10 to 2026-10). Row counts are not known to me; to be recorded in `data_manifest.json`.
- Fields: not listed on the page. Per the brief, only 8 columns are common to all files; layouts and datetime formats vary; membership type is missing in some months.
- Caveats stated by Mobi:
  - Departure and return times are rounded to the nearest hour.
  - Accounts are anonymized.
  - Operations team trips (rebalancing, maintenance) are removed, so rebalancing activity cannot be seen directly.
  - A "Stopover" means a bike locked with the cable lock off-station; the timer keeps running.
- Caveats from the brief: no station coordinates, dock capacity, inventory, cost or price data.
- Files are hosted on Google Drive / Google Sheets, so format and long-term stability are not guaranteed.

### B. Candidate supplements (not downloaded or checked; for the human to evaluate)
- Mobi station list / real-time feed (GBFS) could supply station coordinates and capacity. I did not confirm a URL or license. Not verified.
- City of Vancouver Open Data Portal (https://opendata.vancouver.ca) may host bike network or related layers; the specific dataset and license were not checked.
- Weather: some Mobi files already include temperature per the brief.

## 6. Open items for later stages
- Read the Data License Agreement PDF.
- Confirm whether station coordinates/capacity are obtainable from an official source.
- Verify the $5M claim and the City page (403 for me).
