# December 2026 fact update (2026-12-11)

Sources checked 10-11 Dec 2026: gov.uk FCDO Pakistan (summary + regional risks, updated 10 Dec 2026); travel.gc.ca Pakistan (19 Oct 2026); travel.state.gov Pakistan (16 Jun 2026); Dawn 2037499 + Deep Arrival (Babusar closed 15 Oct 2026, Nagar landslides); The Pakistan Connect (MNJ road closed until summer, 24 Nov 2026); thetraveler.org (Khunjerab snow, 14 Nov 2026); flightsfrom.com ISB-KDU / ISB-GIL (week 52 schedules); Dawn 1940058 + Tribune 2565204 (Deosai camping ban, Sept 2025); Dawn 1961742 (Deosai seasonal hotels/commercial ban for 2026 season); OGRA-based reports (petrol Rs315, 9 Dec 2026); SBP M2M (USD/PKR 276.3, 7 Dec 2026); ProPakistani/Profit (GB vehicle entry fee unchanged).

Pages changed: see git log for "Facts: December 2026". Edits are in edits1.py.

## For Faisal
- Your own trips still sell Deosai camping nights: tours/adventure/7-days ("Skardu Jeep & Deosai Camping Adventure"), tours/photography/8-days ("a night camping for the Milky Way"), and their listings on tours/our-trips, tours/adventure, tours/custom, things-to-do/camping-in-gb callout. Camping in the park has been banned since Sept 2025. Not changed (your product) - decide how to re-route these nights.
- Month pages: DONE 11 Dec 2026 - titles, eyebrows and link text rolled to 2027 (47 pages + research/build_months.py). 2026 event dates in the body kept as history.

## Google Maps status check (11 Dec 2026)
Checked all 62 hotels/restaurants named on hunza|skardu|gilgit /hotels, /restaurants (hunza/food) and the honeymoon pages against Google Places, then opened doubtful ones on Google Maps.
- Removed: Roomy Daastaan Hotel (Google: Permanently closed) from hunza/hotels, hunza/honeymoon, research/hotels/hunza.json, build_honeymoon_pages.py; "10 Best Hotels in Hunza" -> 9 (also hunza/index link text).
- Status notes added: Jahaan (still temporarily closed), Cafe 1972 (may be closed), Mount Feast Restaurant / Food Street Api Xhoq / Hotel One Skardu (no usable listing), City Inn Restaurant (thin listing).
- Corrected: Byarsa Hotel location (Lower Kachura, not Ponedas) on skardu/hotels + skardu/honeymoon; Das-e-Basi (Nomal orchard resort, 4.7 from 164 Google reviews) on gilgit/hotels.
- Note: the hotel/restaurant generators (build_hotels.py, build_restaurants.py) no longer reproduce the live pages (they drop the WhatsApp box, photo credits and hero changes) - edit pages directly, data JSON kept in step.

## Trek operator prices (11 Dec 2026)
Fetched every priced package page (57 listings, 14 treks); Trango, Hunza Guides, K2 Base Camp Treks/Trekking and TourRangers read via browser.
Changed: Snow Lake - Chogori $2,800/21d, Trango $2,795, Moving Mountains $4,300/20d, Hunza Guides no price shown. Concordia - Trango $1,990, Chogori $2,000/15d, Hunza Guides $2,840, K2 Base Camp Trekking $1,990. Gondogoro - Trango $2,095, Broad Peak $2,230/20d, K2 Base Camp Trekking $2,090, Hunza Guides $2,890. Haramosh - TourRangers $550 (Rs 60,000; new URL), Karakoram Backpackers page gone. Hushe - 10Adventures $2,425. K2 BC - Trango $1,990, Hunza Guides $2,840, Epic $4,590. Karambar - TourRangers ~$1,990 (Rs 110,000; new URL). Laila - Chogori $1,600/13d. Nanga Parbat BC - Skardu Trekkers $1,100, Trango $1,690. Rakaposhi - Skardu Trekkers $1,250. Spantik - Chogori $1,600, Trango $3,600, Hunza Guides $3,750/28d, Baltoro page would not load.
Unchanged (confirmed): all others incl. Skardu Trekkers K2 BC $1,400 / Concordia $1,750 / Laila $1,450 / Masherbrum $1,250, Chog Lingsa tiers, Hunza Guides Rupal/Rakaposhi/Rush.
Not re-checked: Google ratings shown beside operators.
