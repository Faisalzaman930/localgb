#!/usr/bin/env python3
"""
Descriptive internal links to the tour pages from high-traffic guides.

Adds one short "rather book a tour?" line (between TOUR-LINKS markers) just
above the related-guides block on each page in LINKS. Idempotent.

Run after page changes:  python3 tour_links.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
START, END = "<!-- TOUR-LINKS:START -->", "<!-- TOUR-LINKS:END -->"

HUNZA = ("/tours/hunza", "Hunza tour packages compared")
SKARDU = ("/tours/skardu", "Skardu tour packages")
FAIRY = ("/tours/fairy-meadows", "Fairy Meadows tour packages and trip cost")
GILGIT = ("/tours/gilgit", "Gilgit tour packages")
ISB = ("/tours/from-islamabad", "tours from Islamabad")
LHR = ("/tours/from-lahore", "tours from Lahore")
GB = ("/tours", "all Gilgit-Baltistan tours")
H5 = ("/tours/hunza/5-days", "a 5-day Hunza tour")
HFAM = ("/tours/hunza/family", "Hunza with the family")
HBUD = ("/tours/hunza/budget", "cheap Hunza tours")
HMOON = ("/hunza/honeymoon", "a honeymoon in Hunza")
SMOON = ("/skardu/honeymoon", "a honeymoon in Skardu")
NMOON = ("/naran-kaghan/honeymoon", "a honeymoon in Naran")
MOONS = ("/travel/honeymoon", "honeymoon ideas for northern Pakistan")
# Our own local-team trips (gen_trip_pages.py)
OURS = ("/tours/our-trips", "all our local-team trips")
OH6 = ("/tours/hunza/6-days", "our 6-day Hunza trip by road")
OH7 = ("/tours/hunza/7-days", "our 7-day Hunza and Nagar trip")
OS5 = ("/tours/skardu/5-days", "our 5-day Skardu trip")
OS6 = ("/tours/skardu/6-days", "our 6-day Skardu and Khaplu trip")
OS7 = ("/tours/skardu/7-days", "our 7-day Skardu trip")
OY = ("/tours/yasin", "our Yasin and Phander trips")
OY6 = ("/tours/yasin/6-days", "our 6-day Yasin and Phander trip")
OY7 = ("/tours/yasin/7-days", "our 7-day Yasin, Phander and Ishkoman trip")
OF5 = ("/tours/fairy-meadows/5-days", "our 5-day Fairy Meadows trip")
OF7 = ("/tours/fairy-meadows/7-days", "our 7-day Fairy Meadows and Hunza trip")
OHS = ("/tours/hunza-skardu", "our Hunza and Skardu trips")
OHS10 = ("/tours/hunza-skardu/10-days", "our 10-day Fairy Meadows, Hunza and Skardu trip")
# Themed collections + trip builder (trips_themes.py)
THM = ("/tours/honeymoon", "our private honeymoon trips")
TFAM = ("/tours/family", "our family trips")
TADV = ("/tours/adventure", "our adventure trips")
TPHO = ("/tours/photography", "our photography trips")
CUSTOM = ("/tours/custom", "our trip builder")

LINKS = {
    "tours": ("Planning Hunza?", [HUNZA, H5, HFAM, HBUD, HMOON]),
    "tours/hunza/family": ("Travelling with kids or grandparents?", [TFAM, HUNZA, CUSTOM]),
    "tours/hunza/budget": ("Other ways to do Hunza:", [HUNZA, H5, HFAM]),
    "hunza": ("Rather have your trip organised?", [H5, OH6, OH7, HUNZA, HFAM]),
    "hunza/places-to-visit": ("Want these sights in a ready-made trip?", [H5, OH7, HUNZA]),
    "hunza/things-to-do": ("Prefer a guided trip that covers these?", [HUNZA, HFAM, FAIRY]),
    "hunza/karimabad": ("Planning a trip to Hunza?", [HUNZA, ISB]),
    "hunza/food": ("Planning the rest of your Hunza trip?", [HUNZA]),
    "hunza/weather": ("Picked your month?", [HUNZA, FAIRY]),
    "skardu": ("Rather have your trip organised?", [OS5, OS6, OS7, SKARDU]),
    "naran-kaghan": ("Planning a trip for two?", [NMOON, MOONS]),
    "travel": ("Planning a honeymoon or family trip?", [THM, TFAM, MOONS, CUSTOM]),
    "travel/honeymoon": ("Ready to book?", [THM, CUSTOM, HUNZA]),
    "hunza/honeymoon": ("Want it planned for you?", [THM, MOONS, CUSTOM]),
    "skardu/honeymoon": ("Want it planned for you?", [THM, MOONS, CUSTOM]),
    "naran-kaghan/honeymoon": ("Want it planned for you?", [THM, MOONS, CUSTOM]),
    "travel/best-time-to-visit-gb": ("Know when you're going?", [HUNZA, SKARDU, FAIRY, GB]),
    "skardu/restaurants": ("Planning the rest of your trip?", [SKARDU, HUNZA]),
    "gilgit/restaurants": ("Planning the rest of your trip?", [GILGIT, HUNZA, FAIRY]),
    "travel/7-day-itinerary": ("Prefer a ready-made version of this itinerary?", [OH7, OS7, OF7, OURS]),
    "travel/14-day-itinerary": ("Prefer a ready-made trip?", [OHS, OHS10, OURS]),
    "travel/budget-gb-itinerary": ("Comparing against a package?", [HBUD, HUNZA, LHR]),
    "fairy-meadows/how-to-reach": ("Rather not arrange the jeep and hike yourself?", [OF5, OF7, FAIRY]),
    "fairy-meadows/best-time-to-visit": ("Know when you're going?", [OF5, OF7, FAIRY]),
    # new: guides -> our trips
    "hunza/things-to-do": ("Prefer a guided trip that covers these?", [H5, OH7, HFAM]),
    "hunza/karimabad": ("Planning a trip to Hunza?", [H5, OH6, HUNZA]),
    "skardu/things-to-do": ("Want these in a ready-made trip?", [OS5, OS6, SKARDU]),
    "skardu/tourist-places": ("Want these sights in a ready-made trip?", [OS5, OS7, OHS]),
    "deosai": ("Rather go with a local team and a 4x4?", [OS5, OS7, OHS10]),
    "yasin": ("Rather go with people from Ghizer?", [OY6, OY7, OY]),
    "yasin/things-to-do": ("Rather have it organised?", [OY6, OY7]),
    "ishkoman": ("Rather go with a local team?", [OY7, OY]),
    "ghizer": ("Rather go with people from Ghizer?", [OY6, OY7, OY]),
    "fairy-meadows": ("Rather have the jeep, hike and cottage sorted?", [OF5, OF7, FAIRY]),
    "gilgit": ("Using Gilgit as a base?", [OY6, H5, OURS]),
    "travel/islamabad-to-skardu": ("Rather leave the logistics to us?", [OS5, OS7]),
    "things-to-do/stargazing-gb": ("Want a trip built around the night sky?", [TPHO, CUSTOM]),
    "things-to-do/cherry-blossom-hunza": ("Want the blossom planned for you?", [("/tours/hunza/blossom", "our Hunza blossom trip"), TPHO]),
    "trekking/rakaposhi-base-camp": ("Rather have it organised?", [("/tours/adventure/6-days", "our 6-day Rakaposhi base camp trip"), TADV]),
    "trekking/nanga-parbat-base-camp": ("Rather have it organised?", [("/tours/adventure/8-days", "our 8-day Nanga Parbat base camp trip"), TADV]),
    "things-to-do/camping-in-gb": ("Want a camping trip planned for you?", [("/tours/adventure/7-days", "our Deosai camping trip"), TADV]),
    "things-to-do/jeep-safari-gb": ("Prefer a ready-made jeep trip?", [TADV, CUSTOM]),
    "travel/islamabad-to-hunza": ("Rather leave the logistics to us?", [OH6, H5]),
}


def block(lead, links):
    a = [f'<a href="{u}">{t}</a>' for u, t in links]
    joined = a[0] if len(a) == 1 else ", ".join(a[:-1]) + " or " + a[-1]
    return (f'{START}\n<div class="callout" style="max-width:820px;margin:2rem auto;"><p>'
            f'<strong>{lead}</strong> See {joined} - day-by-day plans from a local team.</p></div>\n{END}\n')


def main():
    done = 0
    for rel, (lead, links) in LINKS.items():
        path = ROOT / rel / "index.html"
        s = path.read_text(encoding="utf-8")
        new = re.sub(re.escape(START) + r".*?" + re.escape(END) + r"\n?", "", s, flags=re.S)
        anchor = next((a for a in ("<!-- RELATED:START -->", "<!-- WA-HELP:START -->", "<!-- PHOTO-CREDITS:START -->", "<footer>") if a in new), None)
        new = new.replace(anchor, block(lead, links) + anchor, 1)
        if new != s:
            path.write_text(new, encoding="utf-8")
        done += 1
    print(f"tour links on {done} pages")


if __name__ == "__main__":
    main()
