#!/usr/bin/env python3
"""
Our own trips (run by the GB Guide local team) - 5 to 10 day tour pages.

Generates:
  /tours/our-trips                     hub listing every trip
  /tours/hunza/{5,6,7}-days
  /tours/skardu/{5,6,7}-days
  /tours/yasin, /tours/yasin/{6,7,8}-days
  /tours/fairy-meadows/{5,7}-days
  /tours/hunza-skardu, /tours/hunza-skardu/{8,9,10}-days

Destinations picked from Search Console (12 months to Dec 2026): Skardu, Yasin +
Ishkoman, Fairy Meadows and Hunza had the most impressions; "hunza tour packages"
is the biggest tour-intent query. K2 is big too but is a 2-week trek, not a tour.

PRICES: every price comes from PRICING below. They are ESTIMATES built from the
2026 cost ranges in FACTS.md - check them against your real costs before going live.

Run:  python3 gen_trip_pages.py   (then whatsapp_help.py, photo_credits.py, related_links.py)
"""
import html
import json
import math
import re
import urllib.parse
from pathlib import Path

import seo_inject

ROOT = Path(__file__).resolve().parent
DOMAIN = "https://www.gilgitbaltistanguide.com"
WA = "923111915550"
WA_DISPLAY = "+92 311 1915550"
UPDATED = "December 2026"

# ---------------------------------------------------------------- PRICING ---
# Per person, per day, private trip for a group of 4 sharing one vehicle and
# twin rooms. EDIT THESE to match what the team actually pays.
PER_DAY = [  # (label, PKR per person per day)
    ("Your own vehicle, fuel and a local driver who knows the road", 3500),
    ("Family-run guesthouse or small hotel, twin share", 3000),
    ("Breakfast, lunch and dinner, mostly local food", 2500),
    ("Local guide from the valley you're in", 1000),
    ("Our team's fee - shown as its own line, nothing hidden", 1000),
]
COUPLE_EXTRA_PER_DAY = 3500   # 2 people share the vehicle instead of 4
EXTRAS = {                     # whole-group costs, split by group size
    "fm_jeep": ("Raikot-Tato jeep, return (union-fixed fare)", 20000),
    "deosai_jeep": ("4x4 for Deosai (the plateau needs a jeep)", 25000),
}
SPARE_DAY_NOTE = ("If a flight is cancelled or a road closes, we re-plan on the spot. Extra nights are "
                  "charged at cost - the guesthouse and car, no penalty fees.")


def r500(x):
    return int(math.ceil(x / 500.0) * 500)


def price(days, extras):
    base = sum(v for _, v in PER_DAY)
    ex = sum(EXTRAS[e][1] for e in extras)
    group4 = r500(base * days + ex / 4)
    couple = r500((base + COUPLE_EXTRA_PER_DAY) * days + ex / 2)
    return group4, couple


def pkr(n):
    return f"PKR {n:,}"


# ------------------------------------------------------------------ TRIPS ---
# Each day: (title, text). Keep the facts in line with FACTS.md.
TRIPS = [
    # ------------------------------------------------------------- HUNZA ---
    dict(
        slug="tours/hunza/5-days", dest="Hunza", days=5, img="attabad-photo.webp",
        img_alt="Attabad Lake, Upper Hunza",
        title="5 Days Hunza Tour 2026: Local Team, Fair Price, Day-by-Day",
        desc="A 5-day Hunza tour run by a local Gilgit-Baltistan team: fly up, drive back, family guesthouses, your own car and an itemised price. Karimabad, Attabad, Passu and Khunjerab.",
        h1="5 Days in Hunza, With People Who Live Here",
        route="Fly Islamabad → Gilgit, drive back by road", start="Gilgit airport", end="Islamabad",
        season="March to October. Khunjerab Pass for visitors: May to October.",
        extras=[], flight_note="Flight to Gilgit (about PKR 19,000-28,000 one way in 2026).",
        intro="Five days is enough for Hunza if you fly one way. We meet you at Gilgit airport, so you skip the longest drive and get three full days in the valley - forts, villages, Attabad and the China border - before we drive you home.",
        itinerary=[
            ("Fly to Gilgit, drive to Karimabad", "We meet you off the PIA flight and drive up the Karakoram Highway (2-3.5 h), stopping at the Rakaposhi viewpoint. Sunset at Eagle's Nest above Duikar. If the flight is cancelled - it happens - we drive up from Islamabad instead and shift the plan."),
            ("Karimabad: Baltit and Altit", "Baltit Fort in the morning, then a slow walk down through the old village lanes and water channels to Altit Fort. Lunch in Altit. Evening free in the bazaar - we'll point you to where locals actually eat."),
            ("Upper Hunza", "Attabad Lake, Gulmit, the Hussaini suspension bridge, Passu Cones and Borith Lake. Night in Gulmit or Passu at a family-run guesthouse."),
            ("Khunjerab Pass", "Up to the China border at 4,693 m (May-October; Sost-Khunjerab is a few hours each way). We keep the stop short - it's high. Outside the season we swap it for a Passu glacier walk. Back to Karimabad."),
            ("Drive home", "The long day: Hunza to Islamabad by the Karakoram Highway (14-17 h), or via Babusar in summer. Prefer to fly back? We'll drop you at Gilgit airport instead."),
        ],
        faq=[
            ("Is 5 days enough for Hunza?", "Yes, if you fly at least one way. That gives three full days for Karimabad, Upper Hunza and Khunjerab. By road both ways, take our 6-day trip instead."),
            ("What happens if the Gilgit flight is cancelled?", "Our driver collects you in Islamabad and we drive up instead. You lose half a day of sightseeing, not the trip. Extra nights, if needed, are charged at cost."),
        ],
    ),
    dict(
        slug="tours/hunza/6-days", dest="Hunza", days=6, img="hunza-photo.webp", img_alt="Hunza Valley",
        title="6 Days Hunza Tour 2026 by Road: Local Team & Itemised Price",
        desc="A 6-day Hunza tour by road from Islamabad, run by a local team: Karimabad, Attabad, Passu, Khunjerab, family guesthouses and an itemised price with no hidden markup.",
        h1="6 Days in Hunza by Road, Without the Rush",
        route="Islamabad → Hunza → Islamabad by road", start="Islamabad", end="Islamabad",
        season="March to October. Khunjerab Pass for visitors: May to October. Late July to mid-August brings monsoon road closures.",
        extras=[], flight_note="",
        intro="Six days is the shortest Hunza trip we'd do by road both ways. You get three full days in the valley, a night in Gilgit before the drive home, and nobody waking you at 4 am to tick off another viewpoint.",
        itinerary=[
            ("Islamabad to Chilas", "Pick-up from your door in Islamabad or Rawalpindi. Via Babusar Pass in summer (roughly late May to October), otherwise via the Karakoram Highway. 10-12 h with proper stops."),
            ("Chilas to Karimabad", "Past the Nanga Parbat viewpoint and the point near Jaglot where three mountain ranges meet, then up the KKH to Hunza (5-6 h). Sunset at Eagle's Nest."),
            ("Karimabad: Baltit and Altit", "Baltit Fort, the old village lanes, Altit Fort. Afternoon free - walk the water channels or sit at a café over Rakaposhi."),
            ("Upper Hunza", "Attabad Lake, Hussaini suspension bridge, Passu Cones, Borith Lake. Night in Passu or Gulmit."),
            ("Khunjerab Pass, then Gilgit", "Khunjerab (May-October) in the morning, a short stop at the top, then down to Gilgit for the night. Outside the season: a slow morning in Gojal instead."),
            ("Gilgit to Islamabad", "The drive home, 12-16 h. We leave early and stop where the food is good."),
        ],
        faq=[
            ("Why not fly?", "You can - ask us and we'll turn this into a fly-up trip with an extra day in the valley. Gilgit flights are PIA's small ATRs and are often cancelled for cloud, so many people prefer the certainty of the road."),
            ("Is the road safe?", "We drive it all year and check road status every morning. Late July to mid-August is monsoon season, when landslides close sections - we'll tell you honestly if your dates are risky."),
        ],
    ),
    dict(
        slug="tours/hunza/7-days", dest="Hunza", days=7, img="hunza-autumn-photo.webp", img_alt="Hunza Valley in autumn",
        title="7 Days Hunza Tour 2026: Hunza & Nagar With a Local Team",
        desc="A 7-day Hunza and Nagar tour by road with a local Gilgit-Baltistan team: Karimabad, Hopar glacier, Attabad, Passu, Khunjerab. Family guesthouses, your own car, itemised price.",
        h1="7 Days in Hunza and Nagar, at a Local Pace",
        route="Islamabad → Hunza & Nagar → Islamabad by road", start="Islamabad", end="Islamabad",
        season="March to October. Blossom: late March to mid-April. Autumn colour: mid-October to early November.",
        extras=[], flight_note="",
        intro="Seven days lets you add Nagar - the valley across the river from Hunza that most tours skip - and still have a morning with nothing planned. This is the trip we'd give our own friends.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up, then Babusar Pass in summer or the KKH the rest of the year. 10-12 h."),
            ("Chilas to Karimabad", "Nanga Parbat viewpoint, the three-ranges junction near Jaglot, Rakaposhi viewpoint. Sunset at Eagle's Nest."),
            ("Karimabad: Baltit and Altit", "The two forts and the old village between them, at walking pace."),
            ("Nagar: Hopar glacier", "Across the river to Hopar (about 1.5 h) for the glacier viewpoint and village walks. Back to Karimabad for dinner with a local family where we can arrange it."),
            ("Upper Hunza", "Attabad Lake, Gulmit, Hussaini bridge, Passu Cones and Borith Lake. Night in Passu or Gulmit."),
            ("Khunjerab Pass, then Gilgit", "Khunjerab (May-October), then down to Gilgit. Outside the season, a slower Gojal morning."),
            ("Gilgit to Islamabad", "Home by road, 12-16 h."),
        ],
        faq=[
            ("Can we change the order or skip something?", "Yes. It's your own car and your own trip, not a group coach. Tell us on the day and we'll re-plan."),
            ("When is the best time for this trip?", "Late March to mid-April for apricot and cherry blossom, May-June and September-October for steady roads and clear views. Mid-October to early November for autumn colour."),
        ],
    ),
    # ------------------------------------------------------------ SKARDU ---
    dict(
        slug="tours/skardu/5-days", dest="Skardu", days=5, img="skardu-photo.webp", img_alt="Skardu valley",
        title="5 Days Skardu Tour 2026: Local Team, Deosai, Shigar & Khaplu",
        desc="A 5-day Skardu tour run by a local team: fly in and out, Kachura, Deosai, Shigar Fort, Sarfaranga desert and Khaplu. Family guesthouses, your own jeep, itemised price.",
        h1="5 Days in Skardu, Fly In and Fly Out",
        route="Fly Islamabad ⇄ Skardu", start="Skardu airport", end="Skardu airport",
        season="April to October. Deosai is open roughly mid-June to late September.",
        extras=["deosai_jeep"], flight_note="Return flights (about PKR 18,000-30,000 one way in 2026).",
        intro="Skardu is 18 hours or more from Islamabad by road, so for five days we fly. Skardu flights are jets and far more reliable than Gilgit's - and if one is cancelled, our team drives you instead.",
        itinerary=[
            ("Fly to Skardu, Kachura", "We meet you at the airport. Afternoon at Upper Kachura Lake and Shangrila. Night in Skardu."),
            ("Deosai Plains", "By 4x4 past Sadpara Lake up to the plateau (about 2-2.5 h to Bara Pani). Wildflowers, marmots and, if you're lucky, brown bears. Mid-June to late September only - outside that we go to Manthokha waterfall instead."),
            ("Shigar and Sarfaranga", "Shigar Fort and the village around it, then the Sarfaranga cold desert for sunset."),
            ("Khaplu", "East along the Shyok river (3-4 h) to Khaplu Palace and the Chaqchan Mosque. Back to Skardu in the evening."),
            ("Fly home", "A slow morning in Skardu bazaar, then the flight to Islamabad. If it's cancelled, we sort the next flight or drive you down."),
        ],
        faq=[
            ("Is Deosai included?", "Yes, in season (roughly mid-June to late September) - the 4x4 is already in the price. Outside the season, we swap in Manthokha waterfall."),
            ("What if our flight is cancelled?", "We rebook or drive you out by road (about two days). Extra nights are charged at cost."),
        ],
    ),
    dict(
        slug="tours/skardu/6-days", dest="Skardu", days=6, img="shigar-fort-photo.webp", img_alt="Shigar Fort, Baltistan",
        title="6 Days Skardu Tour 2026: Skardu, Deosai & a Night in Khaplu",
        desc="A 6-day Skardu tour with a local team: Kachura, Deosai, Shigar Fort, Sarfaranga, a night in Khaplu and a spare half-day. Fly in and out, itemised price.",
        h1="6 Days in Baltistan, With a Night in Khaplu",
        route="Fly Islamabad ⇄ Skardu", start="Skardu airport", end="Skardu airport",
        season="April to October. Deosai: roughly mid-June to late September.",
        extras=["deosai_jeep"], flight_note="Return flights (about PKR 18,000-30,000 one way in 2026).",
        intro="The extra day buys a night in Khaplu - the quietest, greenest corner of Baltistan - instead of a rushed day trip, and a half-day of slack before your flight home.",
        itinerary=[
            ("Fly to Skardu, Kachura", "Airport pick-up, then Upper Kachura Lake and Shangrila."),
            ("Deosai Plains", "By 4x4 via Sadpara Lake to Bara Pani on the plateau. In the off-season: Manthokha waterfall."),
            ("Shigar and Sarfaranga", "Shigar Fort, a village walk, sunset on the Sarfaranga cold desert."),
            ("To Khaplu", "Along the Shyok (3-4 h). Khaplu Palace, Chaqchan Mosque, and the evening in the village. Night in Khaplu."),
            ("Back to Skardu", "A slow drive back, then Katpana desert and the Kharpocho fort viewpoint over Skardu town."),
            ("Fly home", "Morning flight to Islamabad, with our team on standby if it's cancelled."),
        ],
        faq=[
            ("Can we stay somewhere special in Khaplu or Shigar?", "Yes - the heritage fort hotels are an upgrade we can book. We'll quote the difference separately, at cost."),
            ("Is this good for families?", "Yes. Days are short enough for kids and older parents, and it's your own vehicle, so you stop when you need to."),
        ],
    ),
    dict(
        slug="tours/skardu/7-days", dest="Skardu", days=7, img="deosai-photo.webp", img_alt="Deosai Plains",
        title="7 Days Skardu Tour 2026: Drive Up, Fly Back, With a Local Team",
        desc="A 7-day Skardu tour with a local team: drive up via Chilas and the Skardu road, then Kachura, Deosai, Shigar, Khaplu and fly home. Family guesthouses, itemised price.",
        h1="7 Days in Skardu: Drive Up the Indus, Fly Home",
        route="Islamabad → Skardu by road, fly back", start="Islamabad", end="Skardu airport",
        season="May to October. Deosai: roughly mid-June to late September.",
        extras=["deosai_jeep"], flight_note="Flight home from Skardu (about PKR 18,000-30,000 in 2026).",
        intro="The road into Baltistan - along the Indus gorge from Jaglot - is part of the trip, so we drive it one way and fly back. You see the country change, then skip the long drive home.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up, via Babusar in summer or the KKH. 10-12 h."),
            ("Chilas to Skardu", "Past the three-ranges junction near Jaglot, then up the Indus gorge on the Skardu road (6-8 h). It's a known landslide stretch - we check it the night before."),
            ("Kachura and Sarfaranga", "Upper Kachura Lake, Shangrila, then sunset on the Sarfaranga cold desert."),
            ("Deosai Plains", "By 4x4 via Sadpara Lake to Bara Pani. Off-season: Manthokha waterfall."),
            ("Shigar", "Shigar Fort and the valley's villages and orchards."),
            ("Khaplu", "Khaplu Palace and Chaqchan Mosque, back to Skardu in the evening."),
            ("Fly home", "Flight to Islamabad. If it's cancelled, we rebook or drive you down."),
        ],
        faq=[
            ("Can we drive both ways?", "Yes, add two days for the road home. Or fly both ways and take our 6-day trip."),
            ("Is the Jaglot-Skardu road risky?", "It's one of GB's known weak points for landslides. We check it the evening before and will hold a day rather than push through."),
        ],
    ),
    # ------------------------------------------------------------- YASIN ---
    dict(
        slug="tours/yasin/6-days", dest="Yasin & Ghizer", days=6, img="yasin-photo.webp", img_alt="Yasin Valley, Ghizer",
        title="6 Days Yasin Valley & Phander Tour 2026 With a Local Team",
        desc="A 6-day Yasin Valley and Phander tour run by a local Gilgit-Baltistan team: Gupis, Khalti Lake, Yasin villages, Phander Lake and Shandur in summer. Homestays, itemised price.",
        h1="6 Days in Yasin and Phander, the Valleys Tours Skip",
        route="Fly Islamabad → Gilgit, back by road", start="Gilgit airport", end="Islamabad",
        season="May to October. Shandur Pass: roughly June to September (the polo festival is usually in June).",
        extras=[], flight_note="Flight to Gilgit (about PKR 19,000-28,000 one way in 2026).",
        intro="Yasin and Phander are where people in Gilgit go when they want quiet: poplar-lined villages, clear trout rivers and almost no tour coaches. Few agencies run trips here, because there's no big hotel to fill. That's exactly why we do.",
        itinerary=[
            ("Fly to Gilgit, on to Gupis", "Airport pick-up, the Kargah Buddha on the way out of Gilgit, then up the Ghizer river to Gupis (3-4 h). Night by Khalti Lake."),
            ("Yasin Valley", "Into Yasin (about 1 h from Gupis): Yasin town, the upper villages towards Thoi, and tea with families we know. Night at a guesthouse or homestay."),
            ("Yasin to Phander", "Back through Gupis and up the valley to Phander (about 2 h from Gupis). Evening at Phander Lake."),
            ("Phander or Shandur", "June-September: a day trip to Shandur Pass (about 3,734 m), the polo ground on the roof of the world. Other months: a slow day around Phander and the trout river."),
            ("Phander to Gilgit", "Back down the valley to Gilgit (5-6 h). Dinner in Gilgit's food streets."),
            ("Gilgit to Islamabad", "Home by road (12-16 h), or fly from Gilgit if you prefer."),
        ],
        faq=[
            ("Is Yasin Valley safe for tourists?", "Yes - it's a quiet farming valley and our team is from Ghizer district. Foreigners should carry passport and visa copies for police checkposts, and areas near the Afghan border are restricted, so we keep to the open villages."),
            ("What's the accommodation like?", "Simple, clean family guesthouses and homestays - there are no big hotels here. That's part of why it feels so different from Hunza."),
        ],
    ),
    dict(
        slug="tours/yasin/7-days", dest="Yasin & Ghizer", days=7, img="ishkoman-photo.webp", img_alt="Ishkoman Valley",
        title="7 Days Yasin, Phander & Ishkoman Tour 2026 With a Local Team",
        desc="A 7-day Ghizer tour with a local team: Yasin Valley, Khalti Lake, Phander, Shandur in summer and Ishkoman Valley. Homestays, your own car, itemised price.",
        h1="7 Days in Ghizer: Yasin, Phander and Ishkoman",
        route="Fly Islamabad → Gilgit, back by road", start="Gilgit airport", end="Islamabad",
        season="May to October. Shandur Pass: roughly June to September.",
        extras=[], flight_note="Flight to Gilgit (about PKR 19,000-28,000 one way in 2026).",
        intro="Add a day and you get Ishkoman too - a long, green valley that runs north towards the Karambar. Three of Ghizer's valleys in one trip, with homestays instead of hotels.",
        itinerary=[
            ("Fly to Gilgit, on to Gupis", "Kargah Buddha, then up the Ghizer river to Gupis and Khalti Lake."),
            ("Yasin Valley", "Yasin town and the upper villages towards Thoi. Night in Yasin."),
            ("Yasin to Phander", "Through Gupis to Phander. Evening at Phander Lake."),
            ("Phander or Shandur", "Shandur Pass in summer, or a slow day around Phander."),
            ("Phander to Ishkoman", "Down to Gahkuch and into Ishkoman (Chatorkhand, Imit). Night in the valley."),
            ("Ishkoman to Gilgit", "A morning in Ishkoman's villages, then to Gilgit (3-4 h)."),
            ("Gilgit to Islamabad", "Home by road (12-16 h), or fly."),
        ],
        faq=[
            ("Is the Ishkoman road open?", "The 2026 floods hit parts of Ishkoman, so we check the road before every trip. If it's closed, we swap in Naltar or an extra Yasin day - no penalty."),
            ("Can we fish for trout?", "Phander and Ghizer rivers are known for trout. Fishing needs a permit - ask us and we'll arrange it."),
        ],
    ),
    dict(
        slug="tours/yasin/8-days", dest="Yasin & Ghizer", days=8, img="ghizer-photo.webp", img_alt="Ghizer valley",
        title="8 Days Ghizer Tour 2026 by Road: Yasin, Phander, Shandur & Ishkoman",
        desc="An 8-day Ghizer tour by road from Islamabad with a local team: Yasin Valley, Khalti Lake, Phander, Shandur and Ishkoman. Homestays, your own car, itemised price.",
        h1="8 Days in Ghizer by Road, Start to Finish",
        route="Islamabad → Ghizer → Islamabad by road", start="Islamabad", end="Islamabad",
        season="May to October. Shandur Pass: roughly June to September.",
        extras=[], flight_note="",
        intro="The full Ghizer trip by road, no flights to worry about. Yasin, Phander, Shandur and Ishkoman, with a local team from the district.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up, via Babusar in summer or the KKH. 10-12 h."),
            ("Chilas to Gupis", "To Gilgit, the Kargah Buddha, then up the Ghizer river to Gupis and Khalti Lake."),
            ("Yasin Valley", "Yasin town and the upper villages towards Thoi."),
            ("Yasin to Phander", "Through Gupis to Phander Lake."),
            ("Shandur or Phander", "Shandur Pass in summer, or a slow day by the river."),
            ("Phander to Ishkoman", "Down to Gahkuch and into Ishkoman."),
            ("Ishkoman to Gilgit", "Village morning, then Gilgit for the night."),
            ("Gilgit to Islamabad", "Home by road, 12-16 h."),
        ],
        faq=[
            ("Why go to Ghizer instead of Hunza?", "Fewer people, lower prices, homestays instead of hotel strips, and valleys that still feel like they did before tourism. If you've done Hunza, this is the next trip."),
            ("Can we combine this with Hunza?", "Yes - message us and we'll build a 10-day Hunza and Ghizer trip."),
        ],
    ),
    # ----------------------------------------------------- FAIRY MEADOWS ---
    dict(
        slug="tours/fairy-meadows/5-days", dest="Fairy Meadows", days=5, img="fairymeadows-photo.webp",
        img_alt="Fairy Meadows and Nanga Parbat",
        title="5 Days Fairy Meadows Tour 2026 With a Local Team: Beyal & Nanga Parbat View",
        desc="A 5-day Fairy Meadows tour by road with a local team: the Raikot jeep and Tato hike, two nights under Nanga Parbat, Beyal Camp and the viewpoint. Itemised price.",
        h1="5 Days to Fairy Meadows, With Two Nights Under Nanga Parbat",
        route="Islamabad → Fairy Meadows → Islamabad by road", start="Islamabad", end="Islamabad",
        season="Roughly May to September (cottages open April/May to September/October).",
        extras=["fm_jeep"], flight_note="",
        intro="Most Fairy Meadows packages give you one night and a rush back down. We give you two, so you actually get the morning light on Nanga Parbat and a proper walk to Beyal.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up, via Babusar in summer. 10-12 h."),
            ("Raikot, jeep, hike up", "Register at Raikot Bridge, then the union jeep to Tato (about 2 h - it's a dramatic road), and a 2-3 h hike up to Fairy Meadows. We'll arrange a horse for anyone who'd rather ride. Night in a cottage."),
            ("Beyal Camp and the viewpoint", "Through the forest to Beyal, then on to the Nanga Parbat viewpoint if legs allow. Back to the meadow for the evening. Night in Fairy Meadows."),
            ("Down to Chilas", "Sunrise on the mountain, then hike down, jeep to Raikot and drive to Chilas."),
            ("Chilas to Islamabad", "Home by road."),
        ],
        faq=[
            ("How hard is the Fairy Meadows hike?", "About 5 km and 2-3 hours uphill from Tato to the meadows at 3,300 m. Most reasonably fit people manage it; horses are available."),
            ("Is the jeep included?", "Yes - the return Raikot-Tato jeep is in the price. It's a union-fixed fare, so no haggling."),
        ],
    ),
    dict(
        slug="tours/fairy-meadows/7-days", dest="Fairy Meadows", days=7, img="nanga-parbat-photo.webp",
        img_alt="Nanga Parbat from Fairy Meadows",
        title="7 Days Fairy Meadows & Hunza Tour 2026 With a Local Team",
        desc="A 7-day Fairy Meadows and Hunza tour by road with a local team: two nights under Nanga Parbat, then Karimabad, Attabad and Passu. Itemised price, no hidden markup.",
        h1="7 Days: Fairy Meadows, Then Hunza",
        route="Islamabad → Fairy Meadows → Hunza → Islamabad", start="Islamabad", end="Islamabad",
        season="Roughly May to September.",
        extras=["fm_jeep"], flight_note="",
        intro="Fairy Meadows and Hunza sit on the same road, so it's a waste to do them on separate trips. This one gives you two nights under Nanga Parbat, then two days in Hunza.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up, via Babusar in summer. 10-12 h."),
            ("Up to Fairy Meadows", "Raikot Bridge, the jeep to Tato, and the 2-3 h hike up. Night in a cottage."),
            ("Beyal Camp", "The forest walk to Beyal and the Nanga Parbat viewpoint."),
            ("Down, then on to Hunza", "Hike down, jeep to Raikot, then up the KKH to Karimabad (about 4 h)."),
            ("Karimabad", "Baltit and Altit forts and the old village between them. Sunset at Eagle's Nest."),
            ("Upper Hunza, then Gilgit", "Attabad Lake, Hussaini bridge and Passu Cones, then down to Gilgit for the night."),
            ("Gilgit to Islamabad", "Home by road, 12-16 h."),
        ],
        faq=[
            ("Can we add Khunjerab?", "Yes, add a day (May to October)."),
            ("Is it too much driving?", "Day 1 and day 7 are long road days; the rest are 4 hours or less. That's the honest trade-off of a road trip from Islamabad."),
        ],
    ),
    # ------------------------------------------------- HUNZA + SKARDU ---
    dict(
        slug="tours/hunza-skardu/8-days", dest="Hunza & Skardu", days=8, img="hunza-photo.webp", img_alt="Hunza Valley",
        title="8 Days Hunza & Skardu Tour 2026 With a Local Team",
        desc="An 8-day Hunza and Skardu tour with a local Gilgit-Baltistan team: Karimabad, Attabad, Passu, then Skardu, Shigar and Deosai. Drive up, fly home, itemised price.",
        h1="8 Days: Hunza and Skardu in One Trip",
        route="Islamabad → Hunza → Skardu by road, fly back", start="Islamabad", end="Skardu airport",
        season="May to October. Deosai: roughly mid-June to late September.",
        extras=["deosai_jeep"], flight_note="Flight home from Skardu (about PKR 18,000-30,000 in 2026).",
        intro="The two places everyone wants, joined by road through Gilgit and the Indus gorge - then a flight home from Skardu so you don't drive the whole way back.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up, Babusar in summer or the KKH. 10-12 h."),
            ("Chilas to Karimabad", "Nanga Parbat viewpoint, three-ranges junction, Rakaposhi viewpoint. Sunset at Eagle's Nest."),
            ("Karimabad", "Baltit and Altit forts and the old village."),
            ("Upper Hunza", "Attabad Lake, Hussaini bridge, Passu Cones, Borith Lake."),
            ("Hunza to Skardu", "Down to Gilgit and up the Indus on the Skardu road (7-9 h)."),
            ("Shigar and Kachura", "Shigar Fort, Upper Kachura Lake and sunset on the Sarfaranga desert."),
            ("Deosai or Khaplu", "Deosai by 4x4 in season; Khaplu Palace the rest of the year."),
            ("Fly home", "Flight from Skardu, with our team on standby if it's cancelled."),
        ],
        faq=[
            ("Can we do it all by road?", "Yes - add two days for the drive home from Skardu."),
            ("Which is better, Hunza or Skardu?", "Hunza is villages, forts and orchards; Skardu is lakes, deserts and big open plateaus. They're different enough that doing both is worth it."),
        ],
    ),
    dict(
        slug="tours/hunza-skardu/9-days", dest="Hunza & Skardu", days=9, img="khunjerab-photo.webp", img_alt="Khunjerab Pass",
        title="9 Days Hunza, Khunjerab & Skardu Tour 2026 With a Local Team",
        desc="A 9-day Hunza, Khunjerab and Skardu tour with a local team: Karimabad, Passu, the China border, then Shigar, Kachura and Deosai. Family guesthouses, itemised price.",
        h1="9 Days: Hunza, the China Border and Skardu",
        route="Islamabad → Hunza → Skardu by road, fly back", start="Islamabad", end="Skardu airport",
        season="May to October (Khunjerab for visitors May-October; Deosai mid-June to late September).",
        extras=["deosai_jeep"], flight_note="Flight home from Skardu (about PKR 18,000-30,000 in 2026).",
        intro="Our 8-day trip plus Khunjerab Pass - the 4,693 m border crossing with China at the top of the Karakoram Highway.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up. 10-12 h."),
            ("Chilas to Karimabad", "Viewpoints on the KKH, sunset at Eagle's Nest."),
            ("Karimabad", "Baltit and Altit forts and the old village."),
            ("Upper Hunza", "Attabad Lake, Hussaini bridge, Passu Cones, Borith Lake. Night in Passu."),
            ("Khunjerab Pass", "Up to the border and back, short stop at the top. Night in Karimabad or Gilgit."),
            ("To Skardu", "Gilgit and the Indus gorge road to Skardu."),
            ("Shigar and Kachura", "Shigar Fort, Upper Kachura and Sarfaranga."),
            ("Deosai or Khaplu", "Deosai in season, Khaplu otherwise."),
            ("Fly home", "Flight from Skardu."),
        ],
        faq=[
            ("Do we need a visa for Khunjerab?", "No - you go up to the border and come back. Crossing into China needs a Chinese visa."),
            ("Can foreigners join?", "Yes. You'll need a Pakistan e-visa and passport copies for police checkposts; we handle the checkposts with you."),
        ],
    ),
    dict(
        slug="tours/hunza-skardu/10-days", dest="Hunza & Skardu", days=10, img="fairymeadows-camp-photo.webp",
        img_alt="Fairy Meadows",
        title="10 Days Gilgit-Baltistan Tour 2026: Fairy Meadows, Hunza & Skardu",
        desc="A 10-day Gilgit-Baltistan tour with a local team: Fairy Meadows and Nanga Parbat, Hunza's forts and Attabad Lake, then Skardu, Shigar and Deosai. Itemised price.",
        h1="10 Days Across Gilgit-Baltistan: Fairy Meadows, Hunza and Skardu",
        route="Islamabad → Fairy Meadows → Hunza → Skardu, fly back", start="Islamabad", end="Skardu airport",
        season="May to September (Fairy Meadows and Deosai are summer-only).",
        extras=["fm_jeep", "deosai_jeep"], flight_note="Flight home from Skardu (about PKR 18,000-30,000 in 2026).",
        intro="The big one: Nanga Parbat, Hunza and Baltistan in ten days, in the order the road gives them to you. Best from June to September, when Fairy Meadows and Deosai are both open.",
        itinerary=[
            ("Islamabad to Chilas", "Door pick-up, via Babusar. 10-12 h."),
            ("Up to Fairy Meadows", "Raikot, the jeep to Tato, the hike up."),
            ("Beyal Camp", "Forest walk to Beyal and the Nanga Parbat viewpoint."),
            ("Down, on to Hunza", "Hike and jeep down, then up the KKH to Karimabad."),
            ("Karimabad", "Baltit and Altit forts, sunset at Eagle's Nest."),
            ("Upper Hunza", "Attabad, Hussaini bridge, Passu Cones, Borith Lake."),
            ("Hunza to Skardu", "Gilgit and the Indus gorge road."),
            ("Shigar and Kachura", "Shigar Fort, Upper Kachura, Sarfaranga desert."),
            ("Deosai Plains", "The plateau by 4x4."),
            ("Fly home", "Flight from Skardu."),
        ],
        faq=[
            ("Is 10 days enough for Gilgit-Baltistan?", "It's enough for the three highlights at a pace you'll enjoy. For Yasin and Ghizer too, ask us for a 12-14 day plan."),
            ("Can we do this in spring or autumn?", "Yes, without Fairy Meadows and Deosai - we swap in Khunjerab, Nagar and Khaplu."),
        ],
    ),
]

YASIN_EXTRA = """<h2>Why go to Yasin Valley</h2>
<p>Hunza and Skardu are wonderful, but in summer they're busy: hotel strips, jeep queues at Attabad, coaches at every viewpoint. Yasin is what those places felt like before. The valley floor sits at about 2,200 m, the main town is about 150 km from Gilgit, and most visitors are families from elsewhere in Gilgit-Baltistan rather than tour groups. People speak Burushaski and Khowar, and hospitality here is genuine and unpractised. You'll be invited for tea.</p>
<ul>
<li><strong>Yasin town and Yasin Fort</strong> - an old stone fort near the bazaar, weathered and partly ruined, tied to the 19th-century Great Game.</li>
<li><strong>The upper villages towards Thoi</strong> - farm lanes, irrigation channels and orchards, best on foot with someone who knows the families.</li>
<li><strong>Khalti Lake at Gupis</strong> - a still, green lake on the way in, and our first night on most trips.</li>
<li><strong>Phander</strong> - a quiet lake and trout river further up the Ghizer valley, two hours on from Gupis.</li>
<li><strong>Shandur Pass</strong> - the high polo ground at about 3,734 m, open roughly June to September.</li>
<li><strong>Ishkoman</strong> - a long green valley running north from Gahkuch, on our 7 and 8-day trips.</li>
</ul>
<h2>Best time for a Yasin Valley tour</h2>
<p>June to September is the main season: warm days of around 22-26 &deg;C in July and August, cool nights, and Shandur open. Late April brings apricot and cherry blossom to lower Yasin, and September-October is harvest time with excellent light. From November to March nights drop well below freezing and snow can close the road from Gupis for days, so we don't run trips then. The Shandur Polo Festival is usually held in June; dates are announced in spring.</p>
<h2>How to reach Yasin</h2>
<p>Yasin is reached from Gilgit on the Gilgit-Shandur road: about 2 hours to Gahkuch, another 1-1.5 hours to Gupis, then about an hour up into the Yasin valley. In total that's 4-5 hours by private car. From Islamabad, either drive (12-16 hours to Gilgit, usually with a night in Chilas) or fly to Gilgit on PIA's small ATR planes - about an hour, but often cancelled for cloud. Our 5 and 9-day trips fly both ways, the 6 and 7-day trips fly in and drive out, and the 8 and 10-day trips are road all the way. More detail is in our <a href="/yasin/how-to-reach">how to reach Yasin guide</a>.</p>
<h2>What a Yasin tour costs</h2>
<p>Our private Yasin trips cost from PKR 55,000 per person for 5 days up to PKR 110,000 for 10 days, for a group of 4 in 2026. That covers your own vehicle and a local driver, guesthouses and homestays, all meals, a local guide and our fee - shown as its own line on each trip page. Flights to Gilgit aren't included. There are no ATMs in Yasin, so bring cash from Gilgit for anything personal.</p>
<h2>Where you'll stay</h2>
<p>There are no big hotels in Yasin, Phander or Ishkoman - that's part of the appeal. You'll sleep in simple, clean family guesthouses and homestays, and eat what the family eats. Expect patchy mobile signal: Jazz sometimes works in Yasin town, and not much beyond.</p>
<h2>Is Yasin Valley safe?</h2>
<p>Yes. It's a quiet farming valley, and our team is from Ghizer district. Foreign visitors need passport and visa copies for police checkposts, and areas near the Afghan border are restricted, so we keep to the open villages. In summer 2026 floods hit parts of Ishkoman, so we check every road before a trip and swap the plan if needed.</p>
<p>Read our full <a href="/yasin">Yasin Valley travel guide</a>, <a href="/yasin/things-to-do">things to do in Yasin</a> and <a href="/yasin/weather">Yasin weather by month</a>.</p>"""

YASIN_FAQ = [
    ("How many days do you need for Yasin Valley?", "Five days is the minimum if you fly both ways. Six adds Shandur, seven adds Ishkoman, and nine or ten add Hunza."),
    ("How much does a Yasin Valley tour cost?", "Our private trips start at PKR 55,000 per person for 5 days, for a group of 4 in 2026, including vehicle, driver, guesthouses, meals and a local guide. Flights to Gilgit are extra."),
    ("How far is Yasin from Gilgit?", "About 150 km, or 4-5 hours by private car via Gahkuch and Gupis."),
    ("When is the best time to visit Yasin Valley?", "June to September. Late April for blossom and September-October for harvest colours are also lovely. Winter is very cold and the road can close."),
    ("Can we combine Yasin with Hunza?", "Yes - our 9 and 10-day trips do exactly that."),
]


HS_EXTRA = """<h2>Hunza or Skardu - why not both?</h2>
<p>Hunza is villages, forts, orchards and the Karakoram Highway up to the China border. Skardu is Baltistan: big open valleys, lakes, cold deserts and the Deosai plateau. They're different enough that most people who see one want the other, and they're joined by road through Gilgit and the Indus gorge.</p>
<h2>How the route works</h2>
<p>Every trip starts with a door pick-up in Islamabad and two road days to Hunza, via Babusar Pass in summer or the Karakoram Highway the rest of the year. After Hunza we drive down to Gilgit and up the Jaglot-Skardu road to Baltistan (7-9 hours), then you fly home from Skardu. Skardu flights are jets and far more reliable than Gilgit's, and if one is cancelled our team drives you out instead. The 10-day trip adds two nights at Fairy Meadows under Nanga Parbat before Hunza.</p>
<h2>Best time to go</h2>
<p>May to October. For Deosai (roughly mid-June to late September) and Fairy Meadows (roughly May to September), go between June and September. Late July to mid-August brings monsoon landslides on parts of the route, so we keep a spare plan ready. Khunjerab Pass is open to visitors from May to October.</p>
<h2>What it costs</h2>
<p>From PKR 83,500 per person for 7 days by air, PKR 94,500 for 8 days, PKR 105,500 for 9 days and PKR 121,500 for 10 days, for a group of 4 in 2026, including your own vehicle and driver, guesthouses, all meals, local guides and our fee. Flights aren't included. Every trip page shows the full price breakdown.</p>
<p>Read our <a href="/hunza">Hunza guide</a>, <a href="/skardu">Skardu guide</a> and the <a href="/travel/gilgit-to-skardu">Gilgit to Skardu road guide</a>.</p>"""

HS_FAQ = [
    ("How many days do you need for Hunza and Skardu?", "Seven days if you fly both ways, eight with the road up from Islamabad. Nine days adds Khunjerab Pass, and ten adds Fairy Meadows."),
    ("How much does a Hunza and Skardu tour cost?", "Our private trips start at PKR 83,500 per person for 7 days by air, for a group of 4 in 2026, excluding flights."),
    ("How long is the drive from Hunza to Skardu?", "About 7-9 hours via Gilgit and the Jaglot-Skardu road along the Indus."),
]


DEST_HUBS = {
    "tours/yasin": dict(dest="Yasin & Ghizer", img="yasin-photo.webp", img_alt="Yasin Valley, Ghizer",
                        title="Yasin Valley Tour 2026: 5-10 Day Trips from PKR 55,000",
                        desc="Yasin Valley tour packages by a local Ghizer team: 5-10 day trips to Yasin, Phander, Shandur, Ishkoman and Hunza. Homestays, from PKR 55,000.",
                        h1="Yasin Valley Tour: 5-10 Day Trips With a Local Team",
                        intro="Yasin is one of the most searched valleys in Gilgit-Baltistan and one of the least visited. It runs about 120 km north from Gupis in Ghizer district, with poplar-lined villages, a ruined stone fort and almost no tourist traffic. Very few operators run trips here, because there's no big hotel to fill. Our team is from Ghizer. Pick a length, from 5 to 10 days:",
                        extra=YASIN_EXTRA, faq=YASIN_FAQ),
    "tours/hunza-skardu": dict(dest="Hunza & Skardu", img="hunza-photo.webp", img_alt="Hunza Valley",
                               title="Hunza & Skardu Tour 2026: 7-10 Day Trips from PKR 83,500",
                               desc="Hunza and Skardu tours run by a local team: 8, 9 and 10-day Gilgit-Baltistan trips with family guesthouses, your own car and an itemised price.",
                               h1="Hunza & Skardu Tour Packages: 7-10 Day Trips",
                               extra=HS_EXTRA, faq=HS_FAQ,
                               intro="Both valleys in one trip, joined by road through Gilgit and the Indus gorge. Pick a length, from 7 days by air to 10 days with Fairy Meadows:"),
}

# ------------------------------------------------------------ SEO (Dec 2026) --
# From a Google.pk results check (10 Dec 2026): the top pages put the keyword in
# the H1 and a price in the title, show 25-50 photos, and list their own packages
# on one hub page. These settings apply that to our pages.
SEO = {  # slug: (keyword for title, H1, meta description <= 155 chars, gallery)
    "tours/hunza/5-days": ("Hunza", "5 Days Hunza Tour: Fly Up, Drive Back With a Local Team",
        "5-day Hunza tour by a local GB team: Karimabad, Baltit & Altit forts, Attabad, Passu and Khunjerab. Private car, family guesthouses.",
        ["karimabad", "baltit-fort", "altit-fort", "attabad", "borith-lake", "khunjerab"]),
    "tours/hunza/6-days": ("Hunza", "6 Days Hunza Tour by Road, Without the Rush",
        "6-day Hunza tour by road from Islamabad with a local team: Karimabad, Attabad, Passu, Khunjerab. Private car, family guesthouses, itemised price.",
        ["attabad", "karimabad", "baltit-fort", "gulmit", "khunjerab", "rakaposhi"]),
    "tours/hunza/7-days": ("Hunza", "7 Days Hunza Tour: Hunza and Nagar at a Local Pace",
        "7-day Hunza and Nagar tour by road with a local team: Karimabad, Hopar glacier, Attabad, Passu, Khunjerab. Private car, itemised price.",
        ["rakaposhi", "karimabad", "altit-fort", "attabad", "borith-lake", "khunjerab"]),
    "tours/skardu/5-days": ("Skardu", "5 Days Skardu Tour: Deosai, Shigar & Khaplu by Air",
        "5-day Skardu tour by air with a local team: Kachura, Deosai, Shigar Fort, Sarfaranga desert and Khaplu. Your own jeep, itemised price.",
        ["kachura", "shangrila", "deosai", "shigar-fort", "sarfaranga", "khaplu"]),
    "tours/skardu/6-days": ("Skardu", "6 Days Skardu Tour With a Night in Khaplu",
        "6-day Skardu tour with a local team: Kachura, Deosai, Shigar, Sarfaranga and a night in Khaplu. Fly in and out, itemised price.",
        ["khaplu", "kachura", "deosai", "shigar-valley", "sarfaranga", "kharpocho"]),
    "tours/skardu/7-days": ("Skardu", "7 Days Skardu Tour: Drive Up the Indus, Fly Home",
        "7-day Skardu tour with a local team: drive up via the Indus, then Kachura, Deosai, Shigar and Khaplu, and fly home. Itemised price.",
        ["karakoram-highway", "kachura", "sarfaranga", "deosai", "shigar-fort", "khaplu"]),
    "tours/yasin/6-days": ("Yasin Valley", "6 Days Yasin Valley Tour: Yasin and Phander",
        "6-day Yasin Valley tour with a local Ghizer team: Gupis, Khalti Lake, Yasin villages, Phander Lake and Shandur in summer. Homestays.",
        ["kargah-buddha", "gupis", "khalti", "yasin", "shandur", "shandur-lake"]),
    "tours/yasin/7-days": ("Yasin Valley", "7 Days Yasin Valley Tour: Yasin, Phander & Ishkoman",
        "7-day Yasin Valley tour with a local team: Yasin, Khalti Lake, Phander, Shandur and Ishkoman Valley. Homestays, your own car.",
        ["ishkoman", "gupis", "khalti", "yasin", "shandur", "kargah-buddha"]),
    "tours/yasin/8-days": ("Yasin Valley", "8 Days Yasin Valley & Ghizer Tour by Road",
        "8-day Yasin Valley and Ghizer tour by road with a local team: Yasin, Phander, Shandur and Ishkoman. Homestays, itemised price.",
        ["khalti", "babusar-road", "kargah-buddha", "yasin", "shandur", "ishkoman"]),
    "tours/fairy-meadows/5-days": ("Fairy Meadows", "5 Days Fairy Meadows Tour: Two Nights Under Nanga Parbat",
        "5-day Fairy Meadows tour with a local team: Raikot jeep and Tato hike, two nights under Nanga Parbat, Beyal Camp. Jeep included.",
        ["fairymeadows", "babusar-road", "jeep", "fairymeadows-camp", "nanga-parbat"]),
    "tours/fairy-meadows/7-days": ("Fairy Meadows & Hunza", "7 Days Fairy Meadows & Hunza Tour",
        "7-day Fairy Meadows and Hunza tour with a local team: two nights under Nanga Parbat, then Karimabad, Attabad and Passu.",
        ["nanga-parbat", "fairymeadows", "karimabad", "baltit-fort", "attabad", "gulmit"]),
    "tours/hunza-skardu/8-days": ("Hunza & Skardu", "8 Days Hunza & Skardu Tour",
        "8-day Hunza and Skardu tour with a local team: Karimabad, Attabad, Passu, then Shigar, Kachura and Deosai. Drive up, fly home.",
        ["karimabad", "attabad", "gulmit", "shigar-fort", "kachura", "deosai"]),
    "tours/hunza-skardu/9-days": ("Hunza & Skardu", "9 Days Hunza, Khunjerab & Skardu Tour",
        "9-day Hunza, Khunjerab and Skardu tour with a local team: Karimabad, Passu, the China border, Shigar and Deosai. Itemised price.",
        ["khunjerab", "karimabad", "borith-lake", "shigar-fort", "sarfaranga", "deosai"]),
    "tours/hunza-skardu/10-days": ("Gilgit-Baltistan", "10 Days Gilgit-Baltistan Tour: Fairy Meadows, Hunza & Skardu",
        "10-day Gilgit-Baltistan tour with a local team: Fairy Meadows, Hunza's forts and Attabad, then Skardu, Shigar and Deosai.",
        ["fairymeadows-camp", "nanga-parbat", "baltit-fort", "attabad", "shigar-fort", "deosai"]),
}

ALT = {
    "karimabad": "Karimabad village under the Hunza peaks", "baltit-fort": "Baltit Fort above Karimabad, Hunza",
    "altit-fort": "Altit Fort on its cliff over the Hunza river", "attabad": "Attabad Lake, Upper Hunza",
    "borith-lake": "Borith Lake near Passu, Gojal", "khunjerab": "Khunjerab Pass on the Pakistan-China border",
    "gulmit": "Gulmit village, Upper Hunza", "rakaposhi": "Rakaposhi seen from the Karakoram Highway",
    "kachura": "Upper Kachura Lake, Skardu", "shangrila": "Shangrila (Lower Kachura) near Skardu",
    "deosai": "Deosai Plains, Baltistan", "shigar-fort": "Shigar Fort, Baltistan",
    "shigar-valley": "Shigar Valley orchards and fields", "sarfaranga": "Sarfaranga cold desert near Skardu",
    "khaplu": "Khaplu in the Shyok valley, Ghanche", "kharpocho": "Kharpocho Fort above Skardu town",
    "karakoram-highway": "The Karakoram Highway along the Indus", "kargah-buddha": "The Kargah Buddha carving near Gilgit",
    "gupis": "Gupis on the Ghizer river", "khalti": "Khalti Lake, Gupis", "yasin": "Yasin Valley, Ghizer",
    "shandur": "Shandur Pass polo ground", "shandur-lake": "Shandur Lake on the pass",
    "ishkoman": "Ishkoman Valley, Ghizer", "babusar-road": "The road over Babusar Pass",
    "jeep": "A jeep on a mountain road in Gilgit-Baltistan", "fairymeadows": "Fairy Meadows below Nanga Parbat",
    "fairymeadows-camp": "Cottages at Fairy Meadows", "nanga-parbat": "Nanga Parbat from the Fairy Meadows side",
    "hunza": "Hunza Valley", "skardu": "Skardu valley", "hunza-autumn": "Hunza Valley in autumn",
}

HUB_SEO = {  # hand-written comparison hubs: put our own trips first
    "tours/hunza": ("Hunza", "Hunza Tour Packages 2026: 12 Local Trips from {p}",
                    "Hunza Tour Packages 2026: Our Local Trips & Others Compared",
                    "Hunza tour packages 2026 from {p}: 5-10 day, blossom, autumn, honeymoon and family trips by a local team, plus other operators compared."),
    "tours/skardu": ("Skardu", "Skardu Tour Packages 2026: 10 Local Trips from {p}",
                     "Skardu Tour Packages 2026: Our Local Trips & Others Compared",
                     "Skardu tour packages 2026 from {p}: 5-10 day, autumn, honeymoon and Lahore/Karachi trips by a local team, plus other operators compared."),
    "tours/fairy-meadows": ("Fairy Meadows", "Fairy Meadows Tour Packages 2026: 5-10 Days from {p}",
                            "Fairy Meadows Tour Packages 2026: Our Local Trips & Others Compared",
                            "Fairy Meadows tour packages 2026 from {p}: 5-10 day trips with Hunza, Naltar, Astore and Skardu by a local team, plus other operators compared."),
}


# ---- more trips (trips_more.py): 5-10 days everywhere + seasonal / who-for / from-city
from trips_more import NEW, EXTRAS_MORE, ALT_MORE  # noqa: E402
EXTRAS.update(EXTRAS_MORE)
ALT.update(ALT_MORE)
TITLES, CRUMBS = {}, {}
for _trip, _seo, _title, _crumb in NEW:
    if _trip["slug"] not in SEO:
        TRIPS.append(_trip)
    SEO[_trip["slug"]] = _seo
    if _title:
        TITLES[_trip["slug"]] = _title
    if _crumb:
        CRUMBS[_trip["slug"]] = _crumb


from trips_themes import NEW_THEMED, THEMES, ALT_THEMES  # noqa: E402
ALT.update(ALT_THEMES)
for _trip, _seo, _title, _crumb in NEW_THEMED:
    if _trip["slug"] not in SEO:
        TRIPS.append(_trip)
    SEO[_trip["slug"]] = _seo
THEME_DEST = {k: v[0] for k, v in THEMES.items()}


def is_honeymoon(x):
    return "honeymoon" in x["slug"]


def ordered(trips):
    """Durations first (5, 6, 7...), then the seasonal / who-it's-for / from-city trips."""
    return sorted(trips, key=lambda x: (x["slug"] in CRUMBS, x["days"]))


def card_price(x):
    g4, cp = price(x["days"], x["extras"])
    return f"From {pkr(cp)} pp (for two)" if is_honeymoon(x) else f"From {pkr(g4)} pp (group of 4)"


def trip_name(x):
    return SEO[x["slug"]][1].split(":")[0]


def gallery(names, dest):
    figs = "".join(
        f'<figure><img src="/images/{n}-photo.webp" alt="{html.escape(ALT.get(n, dest))}" loading="lazy" width="600" height="400">'
        f'<figcaption>{html.escape(ALT.get(n, dest))}</figcaption></figure>' for n in names)
    return f'<h2>Photos from this trip</h2><div class="trip-gallery">{figs}</div>'


def trip_img(t):
    return SEO[t["slug"]][3][0]


AGENCY = {"@type": "TravelAgency", "@id": f"{DOMAIN}/#local-team", "name": "GB Guide local team",
          "url": f"{DOMAIN}/tours/our-trips", "telephone": "+92-311-1915550",
          "image": f"{DOMAIN}/images/hunza-photo.webp", "priceRange": "PKR 55,000-121,500 per person",
          "areaServed": "Gilgit-Baltistan, Pakistan",
          "address": {"@type": "PostalAddress", "addressRegion": "Gilgit-Baltistan", "addressCountry": "PK"},
          "parentOrganization": {"@id": f"{DOMAIN}/#org"}}


# ------------------------------------------------------------- CHROME -------
src = (ROOT / "tours/skardu/index.html").read_text(encoding="utf-8")
HEAD_LINKS = re.search(r'(<link rel="preconnect".*?main\.css[^>]*>)', src, re.S).group(1)
NAV = re.search(r'(<nav id="navbar".*?</div>\n)<main', src, re.S).group(1)
FOOTER = re.search(r'(<footer>.*?</script>\n<script id="navScript">.*?</script>)', src, re.S).group(1)

CSS = """<style>
.trip-facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:.8rem;margin:1.6rem 0}
.trip-facts div{background:#F6F2E9;border:1px solid var(--line);border-radius:9px;padding:.8rem 1rem;font-size:.88rem;line-height:1.5}
.trip-facts b{display:block;font-size:.64rem;letter-spacing:.16em;text-transform:uppercase;color:var(--gold-dk);margin-bottom:.25rem}
.trip-price{border:1px solid rgba(200,144,58,.35);border-radius:12px;padding:1.4rem 1.5rem;margin:2rem 0;background:#FFFCF5}
.trip-price .big{font-family:var(--fd,'Fraunces',serif);font-size:2rem;line-height:1.1;color:#1A1712}
.trip-price .small{font-size:.85rem;color:#6B6458}
.trip-price table{width:100%;border-collapse:collapse;margin:1rem 0;font-size:.88rem}
.trip-price td{padding:.45rem 0;border-bottom:1px solid var(--line)}
.trip-price td:last-child{text-align:right;white-space:nowrap;padding-left:1rem}
.trip-book{display:inline-flex;align-items:center;gap:.5rem;padding:.9rem 1.4rem;border-radius:999px;background:#1A7F4B;color:#fff!important;font-weight:700;text-decoration:none!important;margin-top:.4rem}
.trip-book:hover{background:#146B3F}
.trip-days{list-style:none;padding:0;margin:1.2rem 0;counter-reset:d}
.trip-days li{position:relative;padding:0 0 1.2rem 3.4rem;border-left:2px solid rgba(200,144,58,.3);margin-left:1.1rem}
.trip-days li:last-child{border-left-color:transparent}
.trip-days li::before{counter-increment:d;content:counter(d);position:absolute;left:-1.15rem;top:-.1rem;width:2.2rem;height:2.2rem;border-radius:50%;background:#C8903A;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:.9rem}
.trip-days h3{margin:0 0 .3rem;font-size:1.02rem}
.trip-days p{margin:0}
.trip-cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:1rem;margin:1.4rem 0}
.trip-cards a{display:block;border:1px solid var(--line);border-radius:10px;padding:1rem 1.1rem;text-decoration:none;color:inherit;background:#FFFCF5}
.trip-cards a:hover{border-color:#C8903A}
.trip-cards b{display:block;font-size:1rem;margin-bottom:.25rem}
.trip-cards span{font-size:.84rem;color:#6B6458}
.trip-cards img{display:block;max-width:none;width:calc(100% + 2.2rem);margin:-1rem -1.1rem .8rem;height:150px;object-fit:cover;border-radius:10px 10px 0 0}
.trip-cards a{overflow:hidden}
.trip-gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:.8rem;margin:1.2rem 0 2rem}
.trip-gallery figure{margin:0}
.trip-gallery img{display:block;width:100%;height:170px;object-fit:cover;border-radius:8px}
.trip-gallery figcaption{font-size:.76rem;color:#6B6458;margin-top:.3rem;line-height:1.4}
</style>"""

WHY = """<h2>Why travel with us - and not a typical tour</h2>
<p>Most tour packages are built to fill seats: a coach of 25, the cheapest hotel that takes groups, and a schedule that ticks off a dozen spots a day so the brochure looks full. The margin is in the corners they cut. Ours works the other way.</p>
<ul>
<li><strong>A local team, not a booking desk.</strong> We're from Gilgit-Baltistan. Our drivers and guides are from the valleys you'll visit, and they're paid fairly for it.</li>
<li><strong>Just your group.</strong> Your own car and driver - no strangers, no waiting for a coach, stop when you want to.</li>
<li><strong>Family-run places to stay.</strong> Guesthouses run by the people who live there, so your money stays in the valley.</li>
<li><strong>An itemised price.</strong> You see what the car, rooms, food and guide cost, and our fee is its own line. No hidden markup.</li>
<li><strong>Honest about roads and weather.</strong> We check road status every morning and will tell you if your dates are risky - even if it costs us the booking.</li>
<li><strong>Slower days.</strong> Fewer places, more time in each. You'll remember the tea in someone's orchard longer than the tenth viewpoint.</li>
</ul>"""


def wa(msg):
    return f"https://wa.me/{WA}?text={urllib.parse.quote(msg)}"


ICON = '<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Z"/></svg>'


def page(rel, title, desc, crumbs, eyebrow, h1, img, img_alt, caption, body, extra_ld):
    crumb_html = " / ".join(
        [f'<a href="{u}" style="color:inherit">{html.escape(n)}</a>' for n, u in crumbs[:-1]]
        + [f'<span style="color:var(--cream)">{html.escape(crumbs[-1][0])}</span>'])
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{HEAD_LINKS}
{CSS}
<!-- SEO:START --><!-- SEO:END -->
</head>
<body>
{NAV}<main class="article">
<div class="article-head"><div class="art-crumb" style="font-size:.7rem;color:var(--cream-2);margin-bottom:1.4rem;letter-spacing:.04em">{crumb_html}</div>
<div class="article-eyebrow">{eyebrow}</div>
<h1 class="article-title">{html.escape(h1)}</h1>
<div class="article-meta"><span>By <a href="/about"><strong>Faisal Zaman</strong></a> &amp; the GB Guide local team</span><span class="sep">&middot;</span><span>Gilgit-Baltistan</span><span class="sep">&middot;</span><span>Updated {UPDATED}</span></div></div>
<figure class="article-figure"><div class="img" style="background-image:url('/images/{img}')" role="img" aria-label="{html.escape(img_alt)}"></div><figcaption>{html.escape(caption)}</figcaption></figure>
<div class="article-body">
{body}
</div></main>
<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False)}</script>
{FOOTER}
</body>
</html>
"""


# First mention of a place on each trip page links to its guide (only if the page exists).
PLACE_LINKS = [
    ("Baltit Fort", "/hunza/baltit-fort"), ("Altit Fort", "/hunza/altit-fort"),
    ("Attabad Lake", "/hunza/attabad-lake"), ("Passu Cones", "/hunza/passu-cones"),
    ("Borith Lake", "/hunza/borith-lake"), ("Gulmit", "/hunza/gulmit"),
    ("Eagle's Nest", "/hunza/eagle-nest-viewpoint"), ("Khunjerab Pass", "/hunza/khunjerab-pass"),
    ("Khunjerab", "/hunza/khunjerab-pass"), ("Karimabad", "/hunza/karimabad"),
    ("Upper Kachura Lake", "/skardu/kachura-lake"), ("Shangrila", "/skardu/shangrila-resort"),
    ("Sarfaranga cold desert", "/skardu/sarfaranga-cold-desert"), ("Sarfaranga", "/skardu/sarfaranga-cold-desert"),
    ("Shigar Fort", "/skardu/shigar-fort"), ("Khaplu Palace", "/skardu/khaplu-palace"), ("Khaplu", "/skardu/khaplu"),
    ("Sadpara Lake", "/skardu/satpara-lake"), ("Manthokha waterfall", "/skardu/manthokha-waterfall"),
    ("Katpana desert", "/skardu/katpana-desert"), ("Kharpocho", "/skardu/kharpocho-fort"),
    ("Deosai", "/deosai"), ("Kargah Buddha", "/gilgit/kargah-buddha"),
    ("Shandur Pass", "/things-to-do/shandur-polo-festival"), ("Ishkoman", "/ishkoman"),
    ("Phander", "/ghizer"), ("Yasin", "/yasin"), ("Fairy Meadows", "/fairy-meadows"),
    ("Raikot Bridge", "/fairy-meadows/how-to-reach"), ("Babusar Pass", "/travel/islamabad-to-hunza"),
    ("Skardu road", "/travel/gilgit-to-skardu"), ("Naltar", "/naltar"), ("Gilgit", "/gilgit"),
]


def linkify(text, used, self_url):
    out = html.escape(text)
    for name, url in PLACE_LINKS:
        if url in used or url == self_url or not (ROOT / url.strip("/") / "index.html").exists():
            continue
        esc = html.escape(name)
        m = re.search(r"(?<![\w>/-])" + re.escape(esc) + r"(?![\w<])", out)
        if not m or "<a " in out[max(0, m.start() - 200):m.start()] and "</a>" not in out[max(0, m.start() - 200):m.start()]:
            continue
        out = out[:m.start()] + f'<a href="{url}">{esc}</a>' + out[m.end():]
        used.add(url)
    return out


def trip_page(t):
    g4, cp = price(t["days"], t["extras"])
    kw, h1, desc, gal = SEO[t["slug"]]
    couple_first = is_honeymoon(t)
    headline = cp if couple_first else g4
    assert len(desc) <= 155, (t["slug"], len(desc))
    title = TITLES[t["slug"]].format(p=pkr(headline)) if t["slug"] in TITLES else f"{t['days']} Days {kw} Tour 2026 from {pkr(headline)}"
    if len(title + " | Local Team") <= 60:
        title += " | Local Team"
    assert len(title) <= 62, (t["slug"], title)
    t = dict(t, title=title, desc=desc, h1=h1)
    url = f"{DOMAIN}/{t['slug']}"
    parent = t["slug"].rsplit("/", 1)[0]
    msg = (f"Hi Faisal, I'd like to book the {trip_name(t)} trip. "
           f"Our dates: ___, number of people: ___. Could you send me a quote?")
    used = set()
    days_html = "\n".join(f"<li><h3>Day {i}: {html.escape(a)}</h3><p>{linkify(b, used, '/' + t['slug'])}</p></li>"
                          for i, (a, b) in enumerate(t["itinerary"], 1))
    guide = {"Hunza": "/hunza", "Skardu": "/skardu", "Yasin & Ghizer": "/yasin", "Fairy Meadows": "/fairy-meadows",
             "Hunza & Skardu": "/travel/14-day-itinerary", "Honeymoon": "/travel/honeymoon", "Family": "/travel",
             "Friends & Adventure": "/trekking", "Photography": "/things-to-do/stargazing-gb"}[t["dest"]]
    base = sum(v for _, v in PER_DAY)
    rows = "".join(f"<tr><td>{html.escape(l)}</td><td>{pkr(v * t['days'])}</td></tr>" for l, v in PER_DAY)
    rows += "".join(f"<tr><td>{html.escape(EXTRAS[e][0])} (split 4 ways)</td><td>{pkr(r500(EXTRAS[e][1] / 4))}</td></tr>"
                    for e in t["extras"])
    rows += f"<tr><td><strong>Per person, group of 4</strong></td><td><strong>{pkr(g4)}</strong></td></tr>"
    not_incl = ["Entry tickets (forts, parks) - paid at the gate, at the real price",
                "Tips, shopping and anything personal"]
    if t["flight_note"]:
        not_incl.insert(0, t["flight_note"])
    faq = t["faq"] + [
        (f"How much does the {trip_name(dict(t, slug=t['slug']))} cost?",
         f"From {pkr(g4)} per person for a group of 4, or {pkr(cp)} per person for a couple, in 2026. That covers your own vehicle and driver, guesthouses, all meals, a local guide and our fee. Solo travellers and bigger groups: ask for a quote."),
        ("How do we book?",
         f"Message us on WhatsApp ({WA_DISPLAY}) with your dates and group size. We'll send an itemised quote and confirm hotels before you pay anything."),
    ]
    faq_html = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)
    siblings = ordered([x for x in TRIPS if x["slug"] != t["slug"] and x["dest"] == t["dest"]])
    for _k, _v in THEMES.items():  # themed trips also suggest the existing trips that fit the theme
        if _v[0] == t["dest"]:
            siblings += [x for x in TRIPS if x["slug"] in _v[6] and x["slug"] != t["slug"]]
    other = cards(siblings)[len('<div class="trip-cards">'):-len("</div>")]
    body = f"""<p>{html.escape(t['intro'])}</p>
<div class="trip-facts">
<div><b>Length</b>{t['days']} days</div>
<div><b>Route</b>{html.escape(t['route'])}</div>
<div><b>Starts / ends</b>{html.escape(t['start'])} / {html.escape(t['end'])}</div>
<div><b>Best time</b>{html.escape(t['season'])}</div>
</div>
<div class="trip-price">
<div class="small">Private trip, 2026 prices</div>
{('<div class="big">From ' + pkr(cp) + ' <span class="small">per person, for two</span></div>') if couple_first else ('<div class="big">From ' + pkr(g4) + ' <span class="small">per person, group of 4</span></div><div class="small">' + pkr(cp) + ' per person for a couple. Solo or a bigger group? Ask us.</div>')}
<p><a class="trip-book" href="{html.escape(wa(msg))}" target="_blank" rel="noopener">{ICON}Get a quote on WhatsApp</a></p>
</div>
<h2>Day by day</h2>
<ol class="trip-days">
{days_html}
</ol>
<p>{html.escape(SPARE_DAY_NOTE)}</p>
{gallery(gal, t['dest'])}
{WHY}
<h2>What the price pays for</h2>
<div class="trip-price"><table><tbody>{rows}</tbody></table>
<p class="small">Not included: {html.escape('; '.join(not_incl))}.</p></div>
<h2>Good to know</h2>
<ul>
<li>Foreign visitors: carry several copies of your passport and Pakistan visa for police checkposts. We'll help at each one.</li>
<li>Cash is king - ATMs are scarce in the valleys. Bring rupees from Islamabad.</li>
<li>Mobile signal can drop for days during floods or unrest. We'll keep your family's number and stay in touch however we can.</li>
</ul>
{('<h2>Other ' + html.escape(t['dest']) + ' trips</h2><div class="trip-cards">' + other + '</div>') if other else ''}
<p>New to {html.escape(t['dest'])}? Read our <a href="{guide}">{html.escape(t['dest'])} travel guide</a> first. See <a href="/tours/our-trips">all our trips</a>, or compare with <a href="/{parent if (ROOT / parent / 'index.html').exists() else 'tours'}">other {html.escape(t['dest'])} tour options</a>.</p>
<h2>FAQ</h2>
<div class="faq">{faq_html}</div>"""
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "TouristTrip", "name": t["h1"], "description": t["desc"], "url": url,
         "touristType": "Private group", "provider": {"@id": f"{DOMAIN}/#local-team"},
         "image": [f"{DOMAIN}/images/{n}-photo.webp" for n in gal],
         "itinerary": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i, "name": f"Day {i}: {a}", "description": b}
             for i, (a, b) in enumerate(t["itinerary"], 1)]},
         "offers": {"@type": "Offer", "price": headline, "priceCurrency": "PKR", "url": url,
                    "availability": "https://schema.org/InStock",
                    "description": "Per person, private trip for two" if couple_first else "Per person, private trip for a group of 4"}},
        {"@type": "Product", "name": title.split(" from ")[0], "description": desc, "url": url,
         "image": [f"{DOMAIN}/images/{n}-photo.webp" for n in gal],
         "brand": {"@type": "Brand", "name": "GB Guide"},
         "offers": {"@type": "Offer", "price": headline, "priceCurrency": "PKR", "url": url,
                    "availability": "https://schema.org/InStock", "seller": {"@id": f"{DOMAIN}/#local-team"}}},
        AGENCY,
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    crumbs = [("Home", "/"), ("Tours", "/tours")]
    seg = t["slug"].split("/")
    crumbs.append((t["dest"], "/" + "/".join(seg[:2])))
    crumbs.append((CRUMBS.get(t["slug"], f"{t['days']} Days"), "/" + t["slug"]))
    return page(t["slug"], t["title"], t["desc"], crumbs,
                f"{html.escape(t['dest'])} &middot; {t['days']}-day trip &middot; local team", t["h1"],
                t["img"], t["img_alt"], f"{t['img_alt']} - on our {t['days']}-day {t['dest']} trip.", body, ld)


def cards(trips):
    return '<div class="trip-cards">' + "".join(
        f'<a href="/{x["slug"]}"><img src="/images/{trip_img(x)}-photo.webp" alt="{html.escape(ALT.get(trip_img(x), x["dest"]))}" loading="lazy" width="600" height="400">'
        f'<b>{html.escape(trip_name(x))}</b>'
        f'<span>{html.escape(x["route"])}<br>{card_price(x)}</span></a>'
        for x in trips) + "</div>"


def hub_page(rel, h):
    trips = ordered([x for x in TRIPS if x["dest"] == h["dest"]])
    faq = h.get("faq", [])
    faq_html = ("<h2>FAQ</h2><div class=\"faq\">" + "".join(
        f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq) + "</div>") if faq else ""
    body = (f"<p>{html.escape(h['intro'])}</p>\n{cards(trips)}\n{h.get('extra', '')}\n{WHY}\n{faq_html}"
            f"\n<p>See <a href=\"/tours/our-trips\">all our trips</a>.</p>")
    crumbs = [("Home", "/"), ("Tours", "/tours"), (h["dest"], "/" + rel)]
    items = {"@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f"{DOMAIN}/{x['slug']}", "name": SEO[x["slug"]][1]} for i, x in enumerate(trips, 1)]}
    graph = [items, AGENCY] + ([{"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}] if faq else [])
    ld = {"@context": "https://schema.org", "@graph": graph}
    return page(rel, h["title"], h["desc"], crumbs, f"{html.escape(h['dest'])} &middot; local team", h["h1"],
                h["img"], h["img_alt"], h["img_alt"], body, ld)


def theme_hub_page(slug):
    d, title, h1, desc, hero, intro, also = THEMES[slug]
    own = ordered([x for x in TRIPS if x["dest"] == d])
    extra = [next(x for x in TRIPS if x["slug"] == a) for a in also]
    trips = own + extra
    low = min(price(x["days"], x["extras"])[1 if is_honeymoon(x) else 0] for x in trips)
    title, desc = title.format(p=pkr(low)), desc.format(p=pkr(low))
    assert len(title) <= 62 and len(desc) <= 158, (slug, len(title), len(desc))
    custom = (f'<div class="trip-price"><div class="small">Not quite right?</div>'
              f'<div class="big" style="font-size:1.5rem">Design your own {html.escape(d.lower())} trip</div>'
              f'<p class="small">Pick the valleys, the number of days and how you like to stay, and see an estimated price straight away.</p>'
              f'<p><a class="trip-book" href="/tours/custom?theme={slug}">Customize your trip</a></p></div>')
    faq = [(f"Can you change one of these {d.lower()} trips?", "Yes - every trip is private, so we can add or drop days, swap valleys or change hotels. Use the trip builder or message us."),
           ("What's included in the price?", "Your own vehicle and driver, guesthouses, all meals, a local guide and our fee, itemised on each trip page. Flights and entry tickets are extra."),
           ("How do we book?", f"Message us on WhatsApp ({WA_DISPLAY}) with your dates and group size. We confirm hotels and send an itemised quote before you pay anything.")]
    faq_html = "<h2>FAQ</h2><div class=\"faq\">" + "".join(
        f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq) + "</div>"
    body = (f"<p>{html.escape(intro)}</p>\n{custom}\n<h2>Our {html.escape(d.lower())} trips</h2>{cards(trips)}\n{WHY}\n{faq_html}"
            f"\n<p>See <a href=\"/tours/our-trips\">all our trips</a>.</p>")
    graph = [{"@type": "ItemList", "name": f"{d} trips", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f"{DOMAIN}/{x['slug']}", "name": SEO[x["slug"]][1]} for i, x in enumerate(trips, 1)]},
        AGENCY, {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]
    crumbs = [("Home", "/"), ("Tours", "/tours"), (d, "/tours/" + slug)]
    return page("tours/" + slug, title, desc, crumbs, f"{html.escape(d)} &middot; local team", h1,
                f"{hero}-photo.webp", ALT.get(hero, d), ALT.get(hero, d), body, {"@context": "https://schema.org", "@graph": graph})


VALLEYS = [  # (key, label, whole-group extra PKR, extra label)
    ("hunza", "Hunza (Karimabad, Attabad, Passu)", 0, ""), ("khunjerab", "Khunjerab Pass (May-Oct)", 0, ""),
    ("nagar", "Nagar (Hopar glacier)", 0, ""), ("skardu", "Skardu (Kachura, Shigar, Sarfaranga)", 0, ""),
    ("khaplu", "Khaplu", 0, ""), ("deosai", "Deosai Plains (mid-Jun to Sep)", EXTRAS["deosai_jeep"][1], "Deosai 4x4"),
    ("fairy", "Fairy Meadows", EXTRAS["fm_jeep"][1], "Raikot-Tato jeep"), ("yasin", "Yasin & Phander", 0, ""),
    ("naltar", "Naltar lakes", 12000, "Naltar 4x4"), ("shimshal", "Shimshal", 20000, "Shimshal local 4x4"),
    ("astore", "Astore & Rama Meadows", 0, ""), ("naran", "Naran & Babusar", 0, ""),
]


def custom_page():
    per = {k: v for k, v in zip(["vehicle", "room", "meals", "guide", "fee"], [v for _, v in PER_DAY])}
    data = {"vehicleDay": per["vehicle"] * 4, "roomPP": per["room"], "meals": per["meals"], "guide": per["guide"],
            "fee": per["fee"], "valleys": {k: [lbl, ex, exl] for k, lbl, ex, exl in VALLEYS}, "wa": WA,
            "themes": {k: v[0] for k, v in THEMES.items()}}
    checks = "".join(f'<label class="cb"><input type="checkbox" name="v" value="{k}"> {html.escape(lbl)}</label>' for k, lbl, _, _ in VALLEYS)
    theme_opts = '<option value="">Any - just a great trip</option>' + "".join(
        f'<option value="{k}">{html.escape(v[0])}</option>' for k, v in THEMES.items())
    body = f"""<p>Tell us what you'd like and see an estimated price straight away. When it looks right, send it to us on WhatsApp - we'll reply with a day-by-day plan and an itemised quote. Nothing is booked until you say so.</p>
<style>
.tb{{border:1px solid var(--line);border-radius:12px;padding:1.4rem 1.5rem;background:#FFFCF5;margin:1.5rem 0}}
.tb fieldset{{border:0;padding:0;margin:0 0 1.3rem}}
.tb legend{{font-weight:700;margin-bottom:.5rem}}
.tb .cbs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:.35rem .8rem}}
.tb .cb{{font-size:.92rem;display:flex;gap:.45rem;align-items:flex-start}}
.tb select,.tb input[type=number],.tb input[type=text]{{font:inherit;padding:.55rem .7rem;border:1px solid var(--line);border-radius:8px;background:#fff;min-width:200px}}
.tb .row{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem;margin-bottom:1.3rem}}
.tb .row label{{display:flex;flex-direction:column;gap:.35rem;font-weight:600;font-size:.92rem}}
.tb-out{{border-top:1px solid var(--line);padding-top:1.1rem}}
.tb-out .big{{font-family:var(--fd,'Fraunces',serif);font-size:2rem;line-height:1.1}}
.tb-out .small{{font-size:.85rem;color:#6B6458}}
.tb-out table{{width:100%;border-collapse:collapse;font-size:.88rem;margin:.8rem 0}}
.tb-out td{{padding:.35rem 0;border-bottom:1px solid var(--line)}} .tb-out td:last-child{{text-align:right}}
</style>
<form class="tb" id="tb" onsubmit="return false">
<div class="row">
<label>Trip type<select id="tb-theme">{theme_opts}</select></label>
<label>Number of days<input type="number" id="tb-days" min="4" max="21" value="7"></label>
<label>People<input type="number" id="tb-people" min="1" max="20" value="2"></label>
</div>
<div class="row">
<label>Getting there<select id="tb-travel"><option value="road">By road from Islamabad</option><option value="fly1">Fly one way</option><option value="fly2">Fly both ways</option></select></label>
<label>Where you stay<select id="tb-stay"><option value="1">Family guesthouses</option><option value="2">Comfortable hotels</option><option value="4">Boutique &amp; heritage (forts, resorts)</option></select></label>
<label>Starting month<select id="tb-month"><option>Not sure yet</option><option>March</option><option>April</option><option>May</option><option>June</option><option>July</option><option>August</option><option>September</option><option>October</option><option>November</option></select></label>
</div>
<fieldset><legend>Places you'd like to see</legend><div class="cbs">{checks}</div></fieldset>
<div class="row"><label>Anything else?<input type="text" id="tb-notes" placeholder="e.g. we're vegetarian, mother uses a wheelchair, want a fort stay"></label></div>
<div class="tb-out" aria-live="polite">
<div class="small">Estimated price, 2026 (flights and entry tickets extra)</div>
<div class="big" id="tb-pp">-</div>
<div class="small" id="tb-total"></div>
<table><tbody id="tb-rows"></tbody></table>
<p class="small" id="tb-warn"></p>
<p><a class="trip-book" id="tb-send" href="#" target="_blank" rel="noopener">{ICON}Send this to us on WhatsApp</a></p>
<p class="small">This is an estimate from the same costs we use for our ready-made trips. Your final quote may be a little higher or lower depending on dates, hotels and roads.</p>
</div>
</form>
<script>
(function(){{
var D={json.dumps(data, ensure_ascii=False)};
var $=function(i){{return document.getElementById(i)}};
var fmt=function(n){{return 'PKR '+Math.round(n).toLocaleString('en-US')}};
var r500=function(n){{return Math.ceil(n/500)*500}};
try{{var q=new URLSearchParams(location.search);if(q.get('theme')&&D.themes[q.get('theme')])$('tb-theme').value=q.get('theme');
if(q.get('theme')==='honeymoon')$('tb-people').value=2; if(q.get('theme')==='family')$('tb-people').value=4;}}catch(e){{}}
function calc(){{
 var days=Math.max(4,Math.min(21,parseInt($('tb-days').value)||7));
 var n=Math.max(1,Math.min(20,parseInt($('tb-people').value)||2));
 var stay=parseFloat($('tb-stay').value);
 var picks=[].slice.call(document.querySelectorAll('#tb input[name=v]:checked')).map(function(c){{return c.value}});
 var cars=Math.ceil(n/4);
 var vehicle=D.vehicleDay*cars/n, room=D.roomPP*stay*(n===1?2:1);
 var perDay=vehicle+room+D.meals+D.guide+D.fee, extras=0, rows=[];
 rows.push(['Your own vehicle and driver'+(cars>1?' ('+cars+' vehicles)':''),vehicle*days]);
 rows.push([$('tb-stay').options[$('tb-stay').selectedIndex].text+(n===1?' (single room)':', twin share'),room*days]);
 rows.push(['All meals',D.meals*days]); rows.push(['Local guide',D.guide*days]); rows.push(["Our team's fee",D.fee*days]);
 picks.forEach(function(k){{var v=D.valleys[k];if(v[1]){{extras+=v[1]/n;rows.push([v[2]+' (shared)',v[1]/n]);}}}});
 var pp=r500(perDay*days+extras);
 $('tb-pp').textContent='About '+fmt(pp)+' per person';
 $('tb-total').textContent=fmt(pp*n)+' for '+n+(n===1?' person':' people')+', '+days+' days';
 $('tb-rows').innerHTML=rows.map(function(r){{return '<tr><td>'+r[0]+'</td><td>'+fmt(r[1])+'</td></tr>'}}).join('');
 var w=[]; if(picks.length>Math.ceil(days/2))w.push('That\u2019s a lot of places for '+days+' days - we may suggest a day or two more.');
 if($('tb-travel').value==='road'&&days<6)w.push('By road from Islamabad, under 6 days leaves little time in the valleys - flying one way helps.');
 $('tb-warn').textContent=w.join(' ');
 var th=$('tb-theme').value?D.themes[$('tb-theme').value]+' trip':'trip';
 var msg='Hi Faisal, I designed a custom '+th+' on GB Guide:\\n- '+days+' days, '+n+' people\\n- Travel: '+$('tb-travel').options[$('tb-travel').selectedIndex].text+'\\n- Stay: '+$('tb-stay').options[$('tb-stay').selectedIndex].text+'\\n- Month: '+$('tb-month').value+'\\n- Places: '+(picks.length?picks.map(function(k){{return D.valleys[k][0]}}).join('; '):'not sure - please suggest')+($('tb-notes').value?'\\n- Notes: '+$('tb-notes').value:'')+'\\n- Estimate shown: '+fmt(pp)+' per person\\nCould you send me a plan and quote?';
 $('tb-send').href='https://wa.me/'+D.wa+'?text='+encodeURIComponent(msg);
}}
document.getElementById('tb').addEventListener('input',calc);document.getElementById('tb').addEventListener('change',calc);calc();
}})();
</script>
<h2>Or start from a ready-made trip</h2>
<div class="trip-cards">""" + "".join(
        f'<a href="/tours/{k}"><b>{html.escape(v[0])} trips</b><span>{html.escape(v[5][:110])}...</span></a>' for k, v in THEMES.items()) + """
<a href="/tours/our-trips"><b>All our trips</b><span>Hunza, Skardu, Yasin, Fairy Meadows and more, 5 to 10 days.</span></a></div>"""
    crumbs = [("Home", "/"), ("Tours", "/tours"), ("Customize", "/tours/custom")]
    ld = {"@context": "https://schema.org", "@graph": [AGENCY]}
    return page("tours/custom", "Custom Gilgit-Baltistan Tour 2026: Design Your Trip & Price",
                "Design your own private Gilgit-Baltistan tour: pick valleys, days, group size and hotels, see an estimated price instantly, then send it to our local team.",
                crumbs, "Customize &middot; local team", "Design Your Own Gilgit-Baltistan Trip",
                "hunza-photo.webp", "Hunza Valley", "Hunza Valley.", body, ld)


def our_trips_page():
    groups = []
    for dest, blurb in [("Hunza", "Forts, orchards, Attabad Lake and the road to China."),
                        ("Skardu", "Lakes, cold deserts, Deosai and the fort towns of Shigar and Khaplu."),
                        ("Yasin & Ghizer", "The quiet valleys: Yasin, Phander, Shandur and Ishkoman."),
                        ("Fairy Meadows", "Two nights under Nanga Parbat, the ninth-highest mountain on earth."),
                        ("Hunza & Skardu", "The big Gilgit-Baltistan circuit, 8 to 10 days."),
                        ("Honeymoon", "Private trips for two, from 5 to 10 days."),
                        ("Family", "Short drives and easy days for kids and grandparents."),
                        ("Friends & Adventure", "Base-camp hikes, jeep tracks and nights under canvas."),
                        ("Photography", "Planned around sunrise, sunset and clear night skies.")]:
        groups.append(f"<h2>{html.escape(dest)}</h2><p>{html.escape(blurb)}</p>{cards(ordered([x for x in TRIPS if x['dest'] == dest]))}")
    body = ("<p>These are our own trips, run by our local team in Gilgit-Baltistan. Every one is private - your own car, "
            "your own driver, family-run guesthouses - with an itemised price where our fee is a line you can see. "
            "Pick a valley and a length, then message us your dates.</p>\n"
            + WHY + "\n" + "\n".join(groups)
            + "\n<p>Want something else? <a href=\"/tours/custom\">Design your own trip</a> and see a price straight away, or "
              f"<a href=\"{html.escape(wa('Hi Faisal, I would like a custom Gilgit-Baltistan trip. Our dates: ___, people: ___.'))}\" target=\"_blank\" rel=\"noopener\">message us</a>.</p>")
    crumbs = [("Home", "/"), ("Tours", "/tours"), ("Our Trips", "/tours/our-trips")]
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f"{DOMAIN}/{x['slug']}", "name": SEO[x["slug"]][1]} for i, x in enumerate(TRIPS, 1)]}
    return page("tours/our-trips",
                "Gilgit-Baltistan Tours by a Local Team: 5-10 Day Trips 2026",
                "Private 5 to 10-day Gilgit-Baltistan tours run by a local team: Hunza, Skardu, Yasin, Fairy Meadows. Family guesthouses, your own car and an itemised price.",
                crumbs, "Our trips &middot; local team &middot; 2026",
                "Gilgit-Baltistan Tour Packages 2026, Run by a Local Team",
                "hunza-photo.webp", "Hunza Valley", "Hunza Valley.", body, ld)


HUB_START, HUB_END = "<!-- OUR-TRIPS:START -->", "<!-- OUR-TRIPS:END -->"


def hub_banner(dest=None):
    trips = [x for x in TRIPS if dest is None or x["dest"] == dest]
    links = ", ".join(f'<a href="/{x["slug"]}">{x["days"]} days</a>' for x in trips)
    what = f"our own {dest} trips" if dest else "our own 5-10 day trips"
    return (f'{HUB_START}<div class="callout"><h3>Travel with our local team</h3><p>Rather go with people who live here? '
            f'See {what}: {links}. Private car, family guesthouses, itemised price. '
            f'<a href="/tours/our-trips">All our trips</a>.</p></div>{HUB_END}')


def hub_links():
    dests = [("hunza", "Hunza"), ("skardu", "Skardu"), ("yasin", "Yasin & Ghizer"), ("fairy-meadows", "Fairy Meadows"),
             ("hunza-skardu", "Hunza & Skardu")]
    def card(slug, d):
        ts = [x for x in TRIPS if x["dest"] == d]
        low = min(price(x["days"], x["extras"])[1 if is_honeymoon(x) else 0] for x in ts)
        return (f'<a href="/tours/{slug}"><img src="/images/{trip_img(ordered(ts)[0])}-photo.webp" alt="{html.escape(d)}" loading="lazy" width="600" height="400">'
                f'<b>{html.escape(d)} trips</b><span>{len(ts)} trips from {pkr(low)} pp</span></a>')
    by_dest = "".join(card(s, d) for s, d in dests)
    by_theme = "".join(card(k, v[0]) for k, v in THEMES.items())
    return (f'<h3 style="margin:1.4rem 0 .4rem">By destination</h3><div class="trip-cards">{by_dest}</div>'
            f'<h3 style="margin:1.4rem 0 .4rem">By kind of trip</h3><div class="trip-cards">{by_theme}'
            f'<a href="/tours/custom"><b>Design your own</b><span>Pick valleys, days and hotels - see a price straight away.</span></a></div>')


def add_banner(rel, dest):
    p = ROOT / rel / "index.html"
    if not p.exists():
        return
    doc = p.read_text(encoding="utf-8")
    doc = re.sub(r"\n?" + re.escape(HUB_START) + ".*?" + re.escape(HUB_END), "", doc, flags=re.S)
    if rel in HUB_SEO:
        # Lead with our own trips: keyword + price title, new H1, cards, then the comparison.
        d, title, h1, desc = HUB_SEO[rel]
        trips = ordered([x for x in TRIPS if x["dest"] == d])
        low = pkr(min(price(x["days"], x["extras"])[0] for x in trips))
        title, desc = title.format(p=low), desc.format(p=low)
        assert len(title) <= 60 and len(desc) <= 155, (rel, len(title), len(desc))
        doc = re.sub(r"<title>.*?</title>", f"<title>{html.escape(title)}</title>", doc, count=1, flags=re.S)
        doc = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + html.escape(desc) + m.group(2), doc, count=1)
        doc = re.sub(r'(<h1 class="article-title">).*?(</h1>)', lambda m: m.group(1) + html.escape(h1) + m.group(2), doc, count=1, flags=re.S)
        ld = {"@context": "https://schema.org", "@type": "ItemList", "name": f"Our {d} tour packages",
              "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{DOMAIN}/{x['slug']}",
                                   "name": SEO[x["slug"]][1]} for i, x in enumerate(trips, 1)]}
        block = (f'{HUB_START}{CSS}<h2>Our {html.escape(d)} tour packages</h2>'
                 f'<p>These are our own private {html.escape(d)} trips, run by our local team in Gilgit-Baltistan: your own car and driver, '
                 'family-run guesthouses and an itemised price, with our fee as its own line. Prices are per person for a group of 4 in 2026.</p>'
                 f'{cards(trips)}<p><a href="/tours/our-trips">See all our trips</a> - or read on for other operators\' '
                 f'{html.escape(d)} tours, compared honestly.</p>'
                 f'<h2>{html.escape(d)} tours from other operators, compared</h2>'
                 f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>{HUB_END}')
        doc = doc.replace('<div class="article-body">', '<div class="article-body">\n' + block, 1)
    elif '<div class="article-body">' in doc:
        doc = doc.replace('<div class="article-body">', '<div class="article-body">\n' + hub_banner(dest), 1)
    elif "<!-- BYLINE:END -->" in doc:   # the /tours hub uses the section layout
        block = (f'{HUB_START}<section class="section"><div style="max-width:1100px;margin:0 auto">{CSS}'
                 '<span class="label">Our own trips</span><h2 class="section-title">Travel with<br><em>our local team</em></h2>'
                 '<p>Rather go with people who live here? These are our own private trips: your own car and driver, '
                 'family-run guesthouses and an itemised price, with our fee as its own line. '
                 '<a href="/tours/our-trips">See all our trips</a>.</p>'
                 f'{hub_links()}</div></section>{HUB_END}')
        doc = doc.replace("<!-- BYLINE:END -->", "<!-- BYLINE:END -->\n" + block, 1)
    p.write_text(doc, encoding="utf-8")


def main():
    out = []
    for t in TRIPS:
        out.append((t["slug"], trip_page(t)))
    for rel, h in DEST_HUBS.items():
        out.append((rel, hub_page(rel, h)))
    for slug in THEMES:
        out.append(("tours/" + slug, theme_hub_page(slug)))
    out.append(("tours/custom", custom_page()))
    out.append(("tours/our-trips", our_trips_page()))
    for rel, doc in out:
        p = ROOT / rel / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(doc, encoding="utf-8")
        seo_inject.inject(p)
    for rel, dest in [("tours", None), ("tours/hunza", "Hunza"), ("tours/skardu", "Skardu"),
                      ("tours/fairy-meadows", "Fairy Meadows")]:
        add_banner(rel, dest)
        if rel in HUB_SEO:
            seo_inject.inject(ROOT / rel / "index.html")  # refresh OG/Twitter titles
    # sitemap: append new URLs without touching existing lastmod dates
    sm = ROOT / "sitemap.xml"
    xml = sm.read_text(encoding="utf-8")
    add = ""
    for rel, _ in out:
        loc = f"{DOMAIN}/{rel}"
        if f"<loc>{loc}</loc>" not in xml:
            add += f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{seo_inject.TODAY}</lastmod>\n    <priority>0.8</priority>\n  </url>\n"
    sm.write_text(xml.replace("</urlset>", add + "</urlset>"), encoding="utf-8")
    for slug, _ in out:
        print("  wrote /" + slug)
    for t in TRIPS:
        g4, cp = price(t["days"], t["extras"])
        print(f"  {t['slug']:32s} group4 {g4:>8,}  couple {cp:>8,}")


if __name__ == "__main__":
    main()
