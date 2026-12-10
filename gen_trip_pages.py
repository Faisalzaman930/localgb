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
        season="May to October. Shandur Pass: roughly June to September (polo festival in July).",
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

DEST_HUBS = {
    "tours/yasin": dict(dest="Yasin & Ghizer", img="yasin-photo.webp", img_alt="Yasin Valley",
                        title="Yasin Valley Tours 2026: 6, 7 & 8 Day Trips With a Local Team",
                        desc="Yasin Valley, Phander and Ishkoman tours run by a local Gilgit-Baltistan team: 6, 7 and 8-day trips with homestays, your own car and an itemised price.",
                        h1="Yasin, Phander and Ishkoman Tours",
                        intro="Ghizer's valleys are the quietest part of Gilgit-Baltistan - and one of the most searched. Our team is from here. Pick a length:"),
    "tours/hunza-skardu": dict(dest="Hunza & Skardu", img="hunza-photo.webp", img_alt="Hunza Valley",
                               title="Hunza & Skardu Tours 2026: 8, 9 & 10 Day Trips With a Local Team",
                               desc="Hunza and Skardu tours run by a local team: 8, 9 and 10-day Gilgit-Baltistan trips with family guesthouses, your own car and an itemised price.",
                               h1="Hunza and Skardu Tours",
                               intro="Both valleys in one trip, by road through Gilgit and the Indus gorge, flying home from Skardu. Pick a length:"),
}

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
    url = f"{DOMAIN}/{t['slug']}"
    parent = t["slug"].rsplit("/", 1)[0]
    msg = (f"Hi Faisal, I'd like to book the {t['days']}-day {t['dest']} trip. "
           f"Our dates: ___, number of people: ___. Could you send me a quote?")
    used = set()
    days_html = "\n".join(f"<li><h3>Day {i}: {html.escape(a)}</h3><p>{linkify(b, used, '/' + t['slug'])}</p></li>"
                          for i, (a, b) in enumerate(t["itinerary"], 1))
    guide = {"Hunza": "/hunza", "Skardu": "/skardu", "Yasin & Ghizer": "/yasin", "Fairy Meadows": "/fairy-meadows",
             "Hunza & Skardu": "/travel/14-day-itinerary"}[t["dest"]]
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
        (f"How much does the {t['days']}-day {t['dest']} tour cost?",
         f"From {pkr(g4)} per person for a group of 4, or {pkr(cp)} per person for a couple, in 2026. That covers your own vehicle and driver, guesthouses, all meals, a local guide and our fee. Solo travellers and bigger groups: ask for a quote."),
        ("How do we book?",
         f"Message us on WhatsApp ({WA_DISPLAY}) with your dates and group size. We'll send an itemised quote and confirm hotels before you pay anything."),
    ]
    faq_html = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)
    siblings = [x for x in TRIPS if x["slug"] != t["slug"] and x["dest"] == t["dest"]]
    other = "".join(f'<a href="/{x["slug"]}"><b>{x["days"]} days - {html.escape(x["dest"])}</b><span>{html.escape(x["route"])}</span></a>'
                    for x in siblings)
    body = f"""<p>{html.escape(t['intro'])}</p>
<div class="trip-facts">
<div><b>Length</b>{t['days']} days</div>
<div><b>Route</b>{html.escape(t['route'])}</div>
<div><b>Starts / ends</b>{html.escape(t['start'])} / {html.escape(t['end'])}</div>
<div><b>Best time</b>{html.escape(t['season'])}</div>
</div>
<div class="trip-price">
<div class="small">Private trip, 2026 prices</div>
<div class="big">From {pkr(g4)} <span class="small">per person, group of 4</span></div>
<div class="small">{pkr(cp)} per person for a couple. Solo or a bigger group? Ask us.</div>
<p><a class="trip-book" href="{html.escape(wa(msg))}" target="_blank" rel="noopener">{ICON}Get a quote on WhatsApp</a></p>
</div>
<h2>Day by day</h2>
<ol class="trip-days">
{days_html}
</ol>
<p>{html.escape(SPARE_DAY_NOTE)}</p>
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
         "touristType": "Private group", "provider": {"@id": f"{DOMAIN}/#org"},
         "itinerary": {"@type": "ItemList", "itemListElement": [
             {"@type": "ListItem", "position": i, "name": f"Day {i}: {a}", "description": b}
             for i, (a, b) in enumerate(t["itinerary"], 1)]},
         "offers": {"@type": "Offer", "price": g4, "priceCurrency": "PKR", "url": url,
                    "availability": "https://schema.org/InStock",
                    "description": "Per person, private trip for a group of 4"}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}]}
    crumbs = [("Home", "/"), ("Tours", "/tours")]
    seg = t["slug"].split("/")
    crumbs.append((t["dest"], "/" + "/".join(seg[:2])))
    crumbs.append((f"{t['days']} Days", "/" + t["slug"]))
    return page(t["slug"], t["title"], t["desc"], crumbs,
                f"{html.escape(t['dest'])} &middot; {t['days']}-day trip &middot; local team", t["h1"],
                t["img"], t["img_alt"], f"{t['img_alt']} - on our {t['days']}-day {t['dest']} trip.", body, ld)


def cards(trips):
    return '<div class="trip-cards">' + "".join(
        f'<a href="/{x["slug"]}"><b>{x["days"]} days - {html.escape(x["dest"])}</b>'
        f'<span>{html.escape(x["route"])}<br>From {pkr(price(x["days"], x["extras"])[0])} pp (group of 4)</span></a>'
        for x in trips) + "</div>"


def hub_page(rel, h):
    trips = [x for x in TRIPS if x["dest"] == h["dest"]]
    body = f"<p>{html.escape(h['intro'])}</p>\n{cards(trips)}\n{WHY}\n<p>See <a href=\"/tours/our-trips\">all our trips</a>.</p>"
    crumbs = [("Home", "/"), ("Tours", "/tours"), (h["dest"], "/" + rel)]
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f"{DOMAIN}/{x['slug']}", "name": x["h1"]} for i, x in enumerate(trips, 1)]}
    return page(rel, h["title"], h["desc"], crumbs, f"{html.escape(h['dest'])} &middot; local team", h["h1"],
                h["img"], h["img_alt"], h["img_alt"], body, ld)


def our_trips_page():
    groups = []
    for dest, blurb in [("Hunza", "Forts, orchards, Attabad Lake and the road to China."),
                        ("Skardu", "Lakes, cold deserts, Deosai and the fort towns of Shigar and Khaplu."),
                        ("Yasin & Ghizer", "The quiet valleys: Yasin, Phander, Shandur and Ishkoman."),
                        ("Fairy Meadows", "Two nights under Nanga Parbat, the ninth-highest mountain on earth."),
                        ("Hunza & Skardu", "The big Gilgit-Baltistan circuit, 8 to 10 days.")]:
        groups.append(f"<h2>{html.escape(dest)}</h2><p>{html.escape(blurb)}</p>{cards([x for x in TRIPS if x['dest'] == dest])}")
    body = ("<p>These are our own trips, run by our local team in Gilgit-Baltistan. Every one is private - your own car, "
            "your own driver, family-run guesthouses - with an itemised price where our fee is a line you can see. "
            "Pick a valley and a length, then message us your dates.</p>\n"
            + WHY + "\n" + "\n".join(groups)
            + "\n<p>Want something else - Naltar, Astore, a honeymoon or a family trip with grandparents? "
              f"<a href=\"{html.escape(wa('Hi Faisal, I would like a custom Gilgit-Baltistan trip. Our dates: ___, people: ___.'))}\" target=\"_blank\" rel=\"noopener\">Message us</a> and we'll build it.</p>")
    crumbs = [("Home", "/"), ("Tours", "/tours"), ("Our Trips", "/tours/our-trips")]
    ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i, "url": f"{DOMAIN}/{x['slug']}", "name": x["h1"]} for i, x in enumerate(TRIPS, 1)]}
    return page("tours/our-trips",
                "Gilgit-Baltistan Tours by a Local Team: 5-10 Day Trips 2026",
                "Private 5 to 10-day Gilgit-Baltistan tours run by a local team: Hunza, Skardu, Yasin, Fairy Meadows. Family guesthouses, your own car and an itemised price.",
                crumbs, "Our trips &middot; local team &middot; 2026",
                "Gilgit-Baltistan Trips, Run by People Who Live Here",
                "hunza-photo.webp", "Hunza Valley", "Hunza Valley.", body, ld)


HUB_START, HUB_END = "<!-- OUR-TRIPS:START -->", "<!-- OUR-TRIPS:END -->"


def hub_banner(dest=None):
    trips = [x for x in TRIPS if dest is None or x["dest"] == dest]
    links = ", ".join(f'<a href="/{x["slug"]}">{x["days"]} days</a>' for x in trips)
    what = f"our own {dest} trips" if dest else "our own 5-10 day trips"
    return (f'{HUB_START}<div class="callout"><h3>Travel with our local team</h3><p>Rather go with people who live here? '
            f'See {what}: {links}. Private car, family guesthouses, itemised price. '
            f'<a href="/tours/our-trips">All our trips</a>.</p></div>{HUB_END}')


def add_banner(rel, dest):
    p = ROOT / rel / "index.html"
    if not p.exists():
        return
    doc = p.read_text(encoding="utf-8")
    doc = re.sub(re.escape(HUB_START) + ".*?" + re.escape(HUB_END), "", doc, flags=re.S)
    if '<div class="article-body">' in doc:
        doc = doc.replace('<div class="article-body">', '<div class="article-body">\n' + hub_banner(dest), 1)
    elif "<!-- BYLINE:END -->" in doc:   # the /tours hub uses the section layout
        block = (f'{HUB_START}<section class="section"><div style="max-width:1100px;margin:0 auto">{CSS}'
                 '<span class="label">Our own trips</span><h2 class="section-title">Travel with<br><em>our local team</em></h2>'
                 '<p>Rather go with people who live here? These are our own private trips: your own car and driver, '
                 'family-run guesthouses and an itemised price, with our fee as its own line. '
                 '<a href="/tours/our-trips">See all our trips</a>.</p>'
                 f'{cards(TRIPS)}</div></section>{HUB_END}')
        doc = doc.replace("<!-- BYLINE:END -->", "<!-- BYLINE:END -->\n" + block, 1)
    p.write_text(doc, encoding="utf-8")


def main():
    out = []
    for t in TRIPS:
        out.append((t["slug"], trip_page(t)))
    for rel, h in DEST_HUBS.items():
        out.append((rel, hub_page(rel, h)))
    out.append(("tours/our-trips", our_trips_page()))
    for rel, doc in out:
        p = ROOT / rel / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(doc, encoding="utf-8")
        seo_inject.inject(p)
    for rel, dest in [("tours", None), ("tours/hunza", "Hunza"), ("tours/skardu", "Skardu"),
                      ("tours/fairy-meadows", "Fairy Meadows")]:
        add_banner(rel, dest)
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
