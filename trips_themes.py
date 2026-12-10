"""
Themed collections (Dec 2026): Honeymoon, Family, Friends & Adventure, Photography.

Each theme gets a hub at /tours/<theme> listing its own trips (/tours/<theme>/<n>-days)
plus existing trips that fit (ALSO). Imported by gen_trip_pages.py.
Facts follow FACTS.md and the guide pages; prices come from gen_trip_pages.PER_DAY.
"""

THEMES = {
    # slug: (dest label, hub title, H1, meta description <= 155, hero img, intro, existing trips that fit)
    "honeymoon": ("Honeymoon",
                  "Honeymoon Tour Packages 2026: Hunza & Skardu from {p}",
                  "Honeymoon Trips to Hunza & Skardu, Private and Unrushed",
                  "Private honeymoon tour packages to Hunza, Skardu and Fairy Meadows by a local team: 5-10 day trips for two from {p}, or design your own.",
                  "attabad",
                  "Every honeymoon here is private: just the two of you, your own car and driver, and rooms with a view. Pick a ready-made trip below, or design your own and see a price straight away. Prices are per person for two people sharing.",
                  ["tours/hunza/honeymoon", "tours/skardu/honeymoon"]),
    "family": ("Family",
               "Family Tours Hunza & Skardu 2026: 5-10 Days from {p}",
               "Family Trips to Gilgit-Baltistan, Planned for Kids and Grandparents",
               "Family tours to Hunza, Skardu and Naran by a local team: short drives, easy walks, no high-altitude stops. 5-10 day private trips from {p}.",
               "karimabad",
               "Family trips are planned around the people who tire first: shorter driving days, flights where they save a long drive, easy walks, family-run guesthouses and no high-altitude stops unless you want them. Prices are per person for a group of 4.",
               ["tours/hunza/family-by-air"]),
    "adventure": ("Friends & Adventure",
                  "Adventure Tours Gilgit-Baltistan 2026: Treks from {p}",
                  "Adventure Trips with Friends: Treks, Jeeps and Camping",
                  "Adventure tours in Gilgit-Baltistan for friends by a local team: Rakaposhi base camp, Deosai camping, Nanga Parbat, Shimshal and Hushe. From {p}.",
                  "rakaposhi",
                  "For groups of friends who want more than viewpoints: base-camp hikes, nights under canvas on Deosai, jeep tracks to the last villages, and local guides who know the trails. Prices are per person for a group of 4.",
                  ["tours/fairy-meadows/5-days", "tours/hunza/9-days", "tours/skardu/9-days", "tours/hunza/10-days"]),
    "photography": ("Photography",
                    "Photography Tours Gilgit-Baltistan 2026 from {p}",
                    "Photography Trips to Gilgit-Baltistan, Timed for the Light",
                    "Photography tours in Hunza, Skardu, Deosai and Fairy Meadows by a local team: sunrise spots, Milky Way nights, blossom and autumn. From {p}.",
                    "stargazing",
                    "Photography trips run on the light, not the clock: early starts for sunrise, long evenings at the best sunset spots, clear-sky nights for the Milky Way, and no rushing past a scene that's working. Prices are per person for a group of 4.",
                    ["tours/hunza/blossom", "tours/hunza/autumn", "tours/skardu/autumn"]),
}

NEW_THEMED = []  # (trip, seo, title_override_or_None, crumb_or_None)


def add(trip, seo, title=None, crumb=None):
    NEW_THEMED.append((trip, seo, title, crumb))


# ================================================================= HONEYMOON ==
add(dict(slug="tours/honeymoon/5-days", dest="Honeymoon", days=5, img="karimabad-photo.webp", img_alt="Karimabad, Hunza",
         route="Fly Islamabad ⇄ Gilgit, Hunza", start="Gilgit airport", end="Gilgit airport", extras=[],
         flight_note="Return flights to Gilgit not included (about PKR 19,000-28,000 one way in 2026).",
         season="April to October.",
         intro="A short Hunza honeymoon: fly both ways so you don't lose days on the road, and spend three slow days in the valley with nothing rushed.",
         itinerary=[
             ("Fly to Gilgit, on to Karimabad", "We meet you at the airport and drive up the Karakoram Highway, stopping at the Rakaposhi viewpoint. Sunset at Eagle's Nest."),
             ("Karimabad", "Baltit Fort in the morning, the old village and Altit in the afternoon, dinner with a view."),
             ("Attabad and Passu", "Attabad Lake, Gulmit, Passu Cones and Borith Lake, then back to Karimabad."),
             ("A free day", "Cafés, the bazaar, a walk along the water channels - or nothing at all. Your driver is there if you want him."),
             ("Fly home", "Drive to Gilgit for your flight, with our team on standby if it's cancelled."),
         ],
         faq=[("Can you book a nicer hotel?", "Yes - tell us your budget and we'll quote boutique or upper-tier rooms separately, at cost."),
              ("Is 5 days enough for a Hunza honeymoon?", "If you fly both ways, yes. Take 6 or 7 days if you want Khunjerab or Nagar too.")]),
    ("Honeymoon", "5 Days Hunza Honeymoon by Air: Short and Slow",
     "5-day Hunza honeymoon by air with a local team: Karimabad, Eagle's Nest sunset, Attabad and Passu, plus a free day. Private car, rooms with a view.",
     ["karimabad", "baltit-fort", "attabad", "borith-lake", "rakaposhi", "altit-fort"]))

add(dict(slug="tours/honeymoon/7-days", dest="Honeymoon", days=7, img="lulusar-photo.webp", img_alt="Lulusar Lake on the Babusar road",
         route="Islamabad → Naran → Hunza → Islamabad by road", start="Islamabad", end="Islamabad", extras=[],
         flight_note="", season="Late May to October (via Babusar Pass).",
         intro="The classic road-trip honeymoon: a night in Naran, over Babusar Pass past Lulusar Lake, then four nights in Hunza. No flights to worry about.",
         itinerary=[
             ("Islamabad to Naran", "Door pick-up and up the Kaghan valley to Naran (6-9 h)."),
             ("Naran to Karimabad", "Over Babusar Pass past Lulusar Lake, down to Chilas and up the KKH to Hunza. A long, beautiful day."),
             ("Karimabad", "Baltit and Altit forts at your own pace. Sunset at Eagle's Nest."),
             ("Attabad Lake", "Time on and around the lake, then Gulmit for the night."),
             ("Passu and Borith", "Passu Cones, Hussaini bridge and the walk to Borith Lake. Back to Karimabad."),
             ("Karimabad to Chilas", "A slow morning, then down the KKH."),
             ("Chilas to Islamabad", "Home over Babusar and through Naran."),
         ],
         faq=[("Is the drive too long for a honeymoon?", "Days 2 and 7 are long, but they're the scenic days - Babusar and Lulusar are highlights in themselves."),
              ("When can we do this route?", "Late May to October, when Babusar Pass is open.")]),
    ("Honeymoon", "7 Days Naran & Hunza Honeymoon Road Trip",
     "7-day honeymoon road trip with a local team: Naran, Babusar and Lulusar Lake, then four nights in Hunza - Karimabad, Attabad and Passu.",
     ["lulusar", "naran-kaghan", "babusar-road", "karimabad", "attabad", "borith-lake"]))

add(dict(slug="tours/honeymoon/8-days", dest="Honeymoon", days=8, img="shangrila-photo.webp", img_alt="Shangrila (Lower Kachura) near Skardu",
         route="Fly to Gilgit, Hunza → Skardu, fly home", start="Gilgit airport", end="Skardu airport", extras=["deosai_jeep"],
         flight_note="Flights to Gilgit and from Skardu not included (about PKR 18,000-30,000 each way in 2026).",
         season="May to October. Deosai: roughly mid-June to late September.",
         intro="Hunza and Skardu in one honeymoon: forts and orchards first, then lakes, deserts and a night in a fort town. Fly in and out, drive across the middle.",
         itinerary=[
             ("Fly to Gilgit, on to Karimabad", "Airport pick-up, the KKH to Hunza, sunset at Eagle's Nest."),
             ("Karimabad", "Baltit and Altit forts and the old village."),
             ("Attabad and Passu", "Attabad Lake, Passu Cones and Borith Lake."),
             ("Hunza to Skardu", "Down to Gilgit and up the Indus gorge to Skardu (8-10 h)."),
             ("Shangrila and Kachura", "A slow day at Shangrila and Upper Kachura Lake."),
             ("Deosai or Manthokha", "The Deosai plateau by 4x4 in season; Manthokha waterfall otherwise."),
             ("Shigar", "Shigar Fort and the valley, sunset on the Sarfaranga desert. Ask us about a night in the fort."),
             ("Fly home", "Flight from Skardu, with our team on standby."),
         ],
         faq=[("Can we stay in Shigar Fort?", "Yes - it's a heritage hotel. We'll quote it separately, at cost."),
              ("Is the Hunza to Skardu drive hard?", "It's a long day (8-10 h) with plenty of stops, through some of the most dramatic gorge scenery in Pakistan.")]),
    ("Honeymoon", "8 Days Hunza & Skardu Honeymoon",
     "8-day Hunza and Skardu honeymoon with a local team: Karimabad, Attabad, Passu, then Shangrila, Deosai and Shigar Fort. Fly in and out.",
     ["shangrila", "karimabad", "attabad", "kachura", "deosai", "shigar-fort"]))

add(dict(slug="tours/honeymoon/10-days", dest="Honeymoon", days=10, img="fairymeadows-camp-photo.webp", img_alt="Cottages at Fairy Meadows",
         route="Islamabad → Fairy Meadows → Hunza → Skardu, fly home", start="Islamabad", end="Skardu airport",
         extras=["fm_jeep", "deosai_jeep"], flight_note="Flight home from Skardu not included (about PKR 18,000-30,000 in 2026).",
         season="June to September (Fairy Meadows and Deosai both open).",
         intro="The grand honeymoon: two nights in a cottage under Nanga Parbat, Hunza's forts and lakes, then Skardu and Deosai - and a flight home at the end.",
         itinerary=[
             ("Islamabad to Chilas", "Door pick-up, via Babusar. 10-12 h."),
             ("Up to Fairy Meadows", "Raikot, the jeep to Tato and the hike up (horses available). Night in a cottage."),
             ("Fairy Meadows", "A slow morning with Nanga Parbat, then the forest walk to Beyal if you feel like it."),
             ("Down, then to Hunza", "Hike and jeep down, then up the KKH to Karimabad."),
             ("Karimabad", "Baltit and Altit forts. Sunset at Eagle's Nest."),
             ("Attabad and Passu", "Attabad Lake, Passu Cones and Borith Lake."),
             ("Hunza to Skardu", "Gilgit and the Indus gorge road to Skardu."),
             ("Shangrila and Kachura", "A slow lake day."),
             ("Deosai Plains", "The plateau by 4x4 - wildflowers, marmots and huge skies."),
             ("Fly home", "Flight from Skardu."),
         ],
         faq=[("Is Fairy Meadows OK for a honeymoon?", "Yes - the cottages are simple but the setting is unforgettable. Horses can carry you up if you'd rather not hike."),
              ("Can we swap a day for rest?", "Of course - it's your own car and your own trip.")]),
    ("Honeymoon", "10 Days Grand Honeymoon: Fairy Meadows, Hunza & Skardu",
     "10-day honeymoon with a local team: two nights under Nanga Parbat at Fairy Meadows, Hunza's forts and lakes, then Skardu and Deosai.",
     ["fairymeadows-camp", "nanga-parbat", "karimabad", "attabad", "shangrila", "deosai"]))

# ==================================================================== FAMILY ==
add(dict(slug="tours/family/6-days", dest="Family", days=6, img="kachura-photo.webp", img_alt="Upper Kachura Lake, Skardu",
         route="Fly Islamabad ⇄ Skardu", start="Skardu airport", end="Skardu airport", extras=[],
         flight_note="Return flights to Skardu not included (about PKR 18,000-30,000 one way in 2026).",
         season="April to October.",
         intro="Skardu is the easiest big-mountain trip for families: the flights are jets and fairly reliable, and nothing is more than a short drive from town. Lakes, a fort, sand dunes and space to run around.",
         itinerary=[
             ("Fly to Skardu", "Airport pick-up, check in, an easy afternoon at Shangrila."),
             ("Kachura", "Upper Kachura Lake - a short walk down to the water."),
             ("Shigar", "Shigar Fort and its garden, then the Sarfaranga sand dunes, which children love."),
             ("Basho Valley", "About an hour from Skardu: pine forest, meadows and streams for a picnic."),
             ("Skardu town", "Katpana desert and the Kharpocho Fort viewpoint, a slow afternoon in the bazaar."),
             ("Fly home", "Morning flight, with our team on standby if it's cancelled."),
         ],
         faq=[("Is Skardu good for small children?", "Yes - short drives, flat walks and plenty to see. We skip Deosai unless you want it, because of its altitude (about 4,100 m)."),
              ("Can we bring grandparents?", "Yes - the hotel is the same every night and the longest drive is about an hour.")]),
    ("Family", "6 Days Skardu Family Tour by Air",
     "6-day Skardu family tour by air with a local team: one base, short drives, Shangrila, Kachura, Shigar Fort, sand dunes and Basho picnics.",
     ["kachura", "shangrila", "shigar-fort", "sarfaranga", "basho", "katpana"]))

add(dict(slug="tours/family/7-days", dest="Family", days=7, img="naran-kaghan-photo.webp", img_alt="Naran in the Kaghan valley",
         route="Islamabad → Naran → Hunza → Islamabad by road", start="Islamabad", end="Islamabad", extras=[],
         flight_note="", season="Late May to October (via Babusar Pass).",
         intro="Hunza by road for families, broken into shorter days: a night in Naran on the way up, two short driving days instead of one long one, and three nights in one hotel in Hunza.",
         itinerary=[
             ("Islamabad to Naran", "Door pick-up and up the Kaghan valley (6-9 h, with stops)."),
             ("Naran to Chilas", "Over Babusar Pass and down to Chilas - a shorter day."),
             ("Chilas to Karimabad", "Up the KKH with the Rakaposhi viewpoint (5-6 h)."),
             ("Karimabad", "Baltit Fort (there are steps - we go slowly) and a short walk to Altit."),
             ("Attabad and Passu", "Attabad Lake and the view of Passu Cones, with short walks. Back to the same hotel."),
             ("Karimabad to Chilas", "Down the KKH."),
             ("Chilas to Islamabad", "Home over Babusar and through Naran."),
         ],
         faq=[("Are there long drives?", "Day 1 and day 7 are the longest. We stop as often as your family needs."),
              ("Is it safe for children?", "Yes. We check road status every morning and skip Khunjerab's altitude on family trips.")]),
    ("Family", "7 Days Hunza Family Road Trip via Naran",
     "7-day Hunza family road trip with a local team: a night in Naran, shorter driving days, three nights in Karimabad, Attabad and Passu.",
     ["naran-kaghan", "babusar-road", "karimabad", "baltit-fort", "attabad", "gulmit"]))

add(dict(slug="tours/family/8-days", dest="Family", days=8, img="attabad-photo.webp", img_alt="Attabad Lake, Upper Hunza",
         route="Fly to Gilgit, Hunza → Skardu, fly home", start="Gilgit airport", end="Skardu airport", extras=[],
         flight_note="Flights to Gilgit and from Skardu not included (about PKR 18,000-30,000 each way in 2026).",
         season="April to October.",
         intro="Hunza and Skardu for families, flying in and out so the only long drive is the one between them - with plenty of stops.",
         itinerary=[
             ("Fly to Gilgit, on to Karimabad", "Airport pick-up and the KKH to Hunza. Afternoon to settle in."),
             ("Karimabad", "Baltit Fort and Altit at an easy pace."),
             ("Attabad and Passu", "Attabad Lake, Gulmit and Passu Cones, back to the same hotel."),
             ("Hunza to Skardu", "Down to Gilgit and up the Indus gorge (8-10 h), with stops every hour or two."),
             ("Shangrila and Kachura", "A lake day for everyone."),
             ("Shigar and the dunes", "Shigar Fort, then the Sarfaranga sand dunes."),
             ("Basho Valley", "Pine forest and a picnic by the stream."),
             ("Fly home", "Flight from Skardu."),
         ],
         faq=[("Is the Hunza to Skardu drive OK with kids?", "It's the one long day. We break it up with food and play stops - and the scenery helps."),
              ("Can we skip a day of sightseeing?", "Yes - it's your own car and plan.")]),
    ("Family", "8 Days Hunza & Skardu Family Tour",
     "8-day Hunza and Skardu family tour with a local team: fly in and out, Karimabad, Attabad, Shangrila, Shigar Fort, sand dunes and Basho.",
     ["attabad", "karimabad", "kachura", "shigar-fort", "sarfaranga", "basho"]))

add(dict(slug="tours/family/10-days", dest="Family", days=10, img="naltar-lower-lake-photo.webp", img_alt="Naltar Lower Lake",
         route="Islamabad → Naran → Hunza → Naltar → Islamabad by road", start="Islamabad", end="Islamabad", extras=["naltar_4wd"],
         flight_note="", season="Late May to October.",
         intro="The relaxed family road trip: two nights in Naran, three in Hunza and a day at Naltar's lakes, with no day that's all driving except the first and last.",
         itinerary=[
             ("Islamabad to Naran", "Door pick-up and up the Kaghan valley."),
             ("Naran", "A free day: the Kunhar river, a jeep up to Saiful Muluk lake, or just rest."),
             ("Naran to Chilas", "Over Babusar Pass."),
             ("Chilas to Karimabad", "Up the KKH with the Rakaposhi viewpoint."),
             ("Karimabad", "Baltit and Altit forts at an easy pace."),
             ("Attabad and Passu", "Attabad Lake and Passu Cones."),
             ("Hunza to Gilgit", "A slow morning, then down to Gilgit with a stop at the Kargah Buddha."),
             ("Naltar Valley", "Pine forest and the coloured lakes, the last stretch by 4x4. Back to Gilgit."),
             ("Gilgit to Chilas", "Down the KKH."),
             ("Chilas to Islamabad", "Home over Babusar and through Naran."),
         ],
         faq=[("Is 10 days too long with children?", "This trip is built for it - two nights in most places and a free day in Naran."),
              ("Is Saiful Muluk included?", "The jeep to the lake is an optional extra in Naran - we'll arrange it on the day.")]),
    ("Family", "10 Days Family Road Trip: Naran, Hunza & Naltar",
     "10-day family road trip with a local team: two nights in Naran, three in Hunza, a Naltar lakes day. Short drives, private car.",
     ["naltar-lower-lake", "naran-kaghan", "karimabad", "attabad", "kargah-buddha", "naltar-forest"]))

# ================================================================= ADVENTURE ==
add(dict(slug="tours/adventure/6-days", dest="Friends & Adventure", days=6, img="rakaposhi-photo.webp", img_alt="Rakaposhi from the Karakoram Highway",
         route="Fly to Gilgit, Rakaposhi base camp & Hunza, fly home", start="Gilgit airport", end="Gilgit airport", extras=[],
         flight_note="Return flights to Gilgit not included (about PKR 19,000-28,000 one way in 2026).",
         season="May to October.",
         intro="A proper hike to the foot of Rakaposhi (7,788 m): from Minapin up to the base camp at Tagaphari, a night under the glacier, then Hunza to recover.",
         itinerary=[
             ("Fly to Gilgit, on to Minapin", "Airport pick-up and up the KKH to Minapin in Nagar (about 2 h)."),
             ("Hike to Rakaposhi base camp", "Up through the forest to Tagaphari (around 3,300-3,500 m), 5-7 h with a local guide. Night in tents."),
             ("Base camp, then down", "Morning views of the Minapin glacier and the face of Rakaposhi, higher viewpoints if legs allow, then down to Minapin and on to Karimabad."),
             ("Upper Hunza", "Attabad Lake, the Hussaini suspension bridge, Passu Cones and the walk to Borith Lake."),
             ("Karimabad", "Baltit and Altit forts, then down to Gilgit."),
             ("Fly home", "Morning flight from Gilgit."),
         ],
         faq=[("How hard is the Rakaposhi base camp hike?", "Easy to moderate: a long day up (5-7 h) on a steady trail. Reasonable fitness is enough."),
              ("Do we need camping gear?", "No - we provide tents, mats and cooking. Bring a warm sleeping bag or ask us to arrange one.")]),
    ("Friends & Adventure", "6 Days Rakaposhi Base Camp & Hunza Adventure",
     "6-day adventure with a local team: hike to Rakaposhi base camp from Minapin, a night in tents, then Attabad, Hussaini bridge and Passu.",
     ["rakaposhi", "camping", "attabad", "borith-lake", "karimabad", "gulmit"]))

add(dict(slug="tours/adventure/7-days", dest="Friends & Adventure", days=7, img="camping-photo.webp", img_alt="Camping in Gilgit-Baltistan",
         route="Fly Islamabad ⇄ Skardu, Deosai camping", start="Skardu airport", end="Skardu airport", extras=["deosai_jeep"],
         flight_note="Return flights to Skardu not included (about PKR 18,000-30,000 one way in 2026).",
         season="Mid-June to late September (Deosai open).",
         intro="Baltistan by jeep and tent: a night camping on the Deosai plateau at over 4,000 m, the Sarfaranga desert, Basho's forest and Khaplu.",
         itinerary=[
             ("Fly to Skardu", "Airport pick-up, Upper Kachura Lake and Shangrila."),
             ("Shigar and Sarfaranga", "Shigar Fort, then the cold desert by jeep at sunset."),
             ("Up to Deosai", "By 4x4 past Sadpara Lake to Bara Pani. Night camping on the plateau - cold, silent and full of stars."),
             ("Deosai to Skardu", "Sunrise on the plateau, marmots and maybe a brown bear, then back to Skardu."),
             ("Basho Valley", "Pine forest and meadows - camp by the stream or come back to Skardu."),
             ("Khaplu", "Along the Shyok to Khaplu Palace and Chaqchan Mosque."),
             ("Fly home", "Flight from Skardu."),
         ],
         faq=[("How cold is a night on Deosai?", "Very - often near freezing even in summer. We bring warm tents and gear; bring layers."),
              ("Do we need a permit to camp on Deosai?", "It's a national park with an entry fee. We sort the paperwork with you - confirm fees on the day.")]),
    ("Friends & Adventure", "7 Days Skardu Jeep & Deosai Camping Adventure",
     "7-day Skardu adventure with a local team: a night camping on Deosai, Sarfaranga by jeep, Basho valley and Khaplu. Fly in and out.",
     ["camping", "deosai", "sarfaranga", "jeep", "basho", "khaplu"]))

add(dict(slug="tours/adventure/8-days", dest="Friends & Adventure", days=8, img="nanga-parbat-photo.webp", img_alt="Nanga Parbat from the Fairy Meadows side",
         route="Islamabad → Fairy Meadows & Nanga Parbat base camp → Hunza, fly home", start="Islamabad", end="Gilgit airport",
         extras=["fm_jeep"], flight_note="Flight home from Gilgit not included (about PKR 19,000-28,000 in 2026).",
         season="June to September.",
         intro="Three nights at Fairy Meadows with a full day to Nanga Parbat's base camp (about 3,900 m) under the Raikot face, then Hunza to finish.",
         itinerary=[
             ("Islamabad to Chilas", "Door pick-up, via Babusar. 10-12 h."),
             ("Up to Fairy Meadows", "Raikot, the jeep to Tato and the 2-3 h hike up."),
             ("Beyal Camp", "Forest walk to Beyal and the viewpoint, to warm the legs up."),
             ("Nanga Parbat base camp", "A long day out past Beyal to the base camp at around 3,900 m and back, with a local guide."),
             ("Down, then to Hunza", "Hike and jeep down, then up the KKH to Karimabad."),
             ("Upper Hunza", "Attabad Lake, Hussaini suspension bridge and Passu Cones."),
             ("Karimabad to Gilgit", "Baltit Fort, then down to Gilgit."),
             ("Fly home", "Morning flight from Gilgit, or drive if you prefer."),
         ],
         faq=[("How hard is the Nanga Parbat base camp day?", "Easy to moderate but long. Most fit people manage it; there's no technical climbing."),
              ("Is the Raikot jeep road safe?", "It's dramatic and union-run, with experienced local drivers. Walking it isn't allowed.")]),
    ("Friends & Adventure", "8 Days Fairy Meadows & Nanga Parbat Base Camp Trek",
     "8-day adventure with a local team: three nights at Fairy Meadows, Beyal and Nanga Parbat base camp (about 3,900 m), then Attabad and Passu.",
     ["nanga-parbat", "fairymeadows", "fairymeadows-camp", "jeep", "attabad", "karimabad"]))

# =============================================================== PHOTOGRAPHY ==
add(dict(slug="tours/photography/5-days", dest="Photography", days=5, img="stargazing-photo.webp", img_alt="Night sky over Gilgit-Baltistan",
         route="Fly Islamabad ⇄ Gilgit, Hunza", start="Gilgit airport", end="Gilgit airport", extras=[],
         flight_note="Return flights to Gilgit not included (about PKR 19,000-28,000 one way in 2026).",
         season="April to October. Moonless weeks are best for night skies.",
         intro="Hunza for photographers in five days: sunrise and sunset at the spots locals use, Passu Cones at first light, and a clear-sky night for the stars.",
         itinerary=[
             ("Fly to Gilgit, on to Karimabad", "The Rakaposhi viewpoint in the afternoon light, sunset at Eagle's Nest."),
             ("Karimabad", "Sunrise over the valley from above Baltit, the old village lanes in soft morning light, Altit in the evening."),
             ("Upper Hunza", "Attabad Lake's colour at midday, then Passu for the cones at sunset. Night in Passu for dark skies."),
             ("Passu sunrise", "First light on Passu Cones and Borith Lake, then back to Karimabad."),
             ("Fly home", "Drive to Gilgit for your flight."),
         ],
         faq=[("When is the best time for Milky Way photos?", "Roughly April to October, in the week either side of a new moon, from spots away from town lights like Passu."),
              ("Can we stay longer at a spot?", "Yes - photography trips run on the light. Your driver waits.")]),
    ("Photography", "5 Days Hunza Photography Tour: Sunrise, Sunset & Stars",
     "5-day Hunza photography tour with a local team: Eagle's Nest sunsets, Passu Cones at sunrise, Attabad and a dark-sky night. Private car.",
     ["stargazing", "karimabad", "rakaposhi", "attabad", "gulmit", "borith-lake"]))

add(dict(slug="tours/photography/8-days", dest="Photography", days=8, img="deosai-photo.webp", img_alt="Deosai Plains, Baltistan",
         route="Fly Islamabad ⇄ Skardu, with a Deosai night", start="Skardu airport", end="Skardu airport", extras=["deosai_jeep"],
         flight_note="Return flights to Skardu not included (about PKR 18,000-30,000 one way in 2026).",
         season="Mid-June to August for Deosai wildflowers; moonless weeks for the night sky.",
         intro="Baltistan's landscapes at their best light: desert sunrises, lake reflections, a night on the Deosai plateau for wildflowers and the Milky Way, and the fort towns of Shigar and Khaplu.",
         itinerary=[
             ("Fly to Skardu", "Afternoon at Upper Kachura and Shangrila for reflections."),
             ("Sarfaranga sunrise", "Dunes against snow peaks at first light, then Shigar Fort."),
             ("Katpana and Kharpocho", "Katpana desert at sunset, Skardu from the Kharpocho viewpoint."),
             ("Up to Deosai", "Wildflowers and marmots in the afternoon, a night camping for the Milky Way."),
             ("Deosai sunrise", "First light on the plateau, Sheosar Lake if the day allows, then back to Skardu."),
             ("Khaplu", "Khaplu Palace and Chaqchan Mosque in evening light. Night in Khaplu."),
             ("Back via Manthokha", "The waterfall in the morning, back to Skardu."),
             ("Fly home", "Flight from Skardu."),
         ],
         faq=[("When are Deosai's wildflowers best?", "Usually July and early August."),
              ("Do I need a tripod?", "Bring one - the night on Deosai and the sunrise shoots are the highlights.")]),
    ("Photography", "8 Days Skardu & Deosai Photography Tour",
     "8-day Skardu and Deosai photography tour with a local team: Sarfaranga sunrise, lake reflections, a Milky Way night on Deosai and Khaplu.",
     ["deosai", "sarfaranga", "kachura", "sheosar-lake", "katpana", "khaplu"]))

add(dict(slug="tours/photography/10-days", dest="Photography", days=10, img="nanga-parbat-photo.webp", img_alt="Nanga Parbat from the Fairy Meadows side",
         route="Islamabad → Fairy Meadows → Hunza → Skardu, fly home", start="Islamabad", end="Skardu airport",
         extras=["fm_jeep", "deosai_jeep"], flight_note="Flight home from Skardu not included (about PKR 18,000-30,000 in 2026).",
         season="June to September.",
         intro="The big Karakoram photo trip: Nanga Parbat at sunrise from Fairy Meadows, Hunza's peaks and forts, Khunjerab, and Baltistan's deserts and plateau.",
         itinerary=[
             ("Islamabad to Chilas", "Door pick-up, via Babusar - Lulusar Lake on the way."),
             ("Up to Fairy Meadows", "Raikot, the jeep and the hike. Nanga Parbat at sunset."),
             ("Fairy Meadows sunrise", "First light on the Raikot face, Beyal in the afternoon."),
             ("Down, then to Hunza", "Hike and jeep down, Rakaposhi viewpoint at golden hour."),
             ("Karimabad", "Eagle's Nest at sunrise, Baltit and Altit."),
             ("Upper Hunza", "Attabad, Hussaini bridge, Passu Cones at sunset."),
             ("Khunjerab Pass", "The border at 4,693 m (May-October), back to Karimabad."),
             ("Hunza to Skardu", "Through the Indus gorge to Skardu."),
             ("Sarfaranga and Deosai", "Desert sunrise, then the plateau in the afternoon light."),
             ("Fly home", "Flight from Skardu."),
         ],
         faq=[("Is 10 days enough for a Karakoram photo trip?", "For the highlights at good light, yes. Ask us to slow it down to 12-14 days."),
              ("Can we add a night on Deosai?", "Yes - add a day for a Milky Way night on the plateau.")]),
    ("Photography", "10 Days Karakoram Photography Tour: Fairy Meadows to Skardu",
     "10-day Karakoram photography tour with a local team: Nanga Parbat sunrise, Hunza, Khunjerab, Sarfaranga and Deosai. Private car.",
     ["nanga-parbat", "fairymeadows", "rakaposhi", "borith-lake", "sarfaranga", "deosai"]))

ALT_THEMES = {
    "stargazing": "Night sky over Gilgit-Baltistan", "camping": "Camping in Gilgit-Baltistan",
    "lulusar": "Lulusar Lake on the Babusar road", "shogran": "Shogran, Kaghan valley",
}
