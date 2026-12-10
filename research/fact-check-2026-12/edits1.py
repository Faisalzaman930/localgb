"""December 2026 fact update, batch 1: updates pages, safety page, Deosai camping/hotel ban.
Each edit: (file, old, new, count) - count = expected occurrences (replace all)."""
import os, sys, json
ROOT = "/home/claude/localgb"

DEC_ROAD = ('<strong>Updated December 2026:</strong> winter has arrived. Heavy snow closed Babusar Pass to all traffic on 15 October 2026, '
            'and the Kaghan side of the route (the Mansehra-Naran-Jalkhad road) was closed in late November until next summer, so the KKH is now the only road in. '
            'The same mid-October storm set off landslides on the KKH in Nagar, where two men were killed near Pissan. Snow at Khunjerab in November stranded vehicles near the border, '
            'so treat Khunjerab as off the tourist map until spring. Deosai is snowbound until about June. The KKH and the Gilgit-Skardu road stay open in winter but can close for hours or days after snow or landslides; '
            'call the police helpline 15 for current conditions before you drive.<br><br><strong>October 2026:</strong>')

EDITS = [
 # ---------------- road & pass status
 ("updates/gilgit-baltistan-road-pass-status-2026/index.html", '<strong>Updated October 2026:</strong>', DEC_ROAD, 1),
 ("updates/gilgit-baltistan-road-pass-status-2026/index.html", '<span>Updated October 2026</span>', '<span>Updated December 2026</span>', 1),
 ("updates/gilgit-baltistan-road-pass-status-2026/index.html", 'Updated October 2026: how GB', 'Updated December 2026: how GB', 5),
 ("updates/gilgit-baltistan-road-pass-status-2026/index.html",
  'Usually closes with snow in late October-November (in 2025 snow shut it from ~6 November and it formally closed 28-29 November).</li>',
  'Usually closes with snow in late October-November (in 2025 snow shut it from ~6 November and it formally closed 28-29 November). In 2026 heavy snow closed it on 15 October, and the Kaghan approach road was closed in late November until next summer.</li>', 1),
 ("updates/gilgit-baltistan-road-pass-status-2026/index.html",
  'Landslides closed the Sost-Khunjerab road for a time in early September 2026.</li>',
  'Landslides closed the Sost-Khunjerab road for a time in early September 2026, and snow stranded vehicles near the top in November.</li>', 1),
 ("updates/gilgit-baltistan-road-pass-status-2026/index.html",
  'July 2026 floods damaged part of the Deosai road.</li>',
  'July 2026 floods damaged part of the Deosai road. Camping inside the park was banned after a bear attack in September 2025, and seasonal hotels and camps were banned for the 2026 season - check the current rules before you plan a night there.</li>', 1),

 # ---------------- best time to visit
 ("updates/best-time-to-visit-gilgit-baltistan-2026/index.html", '<span>Updated October 2026</span>', '<span>Updated December 2026</span>', 1),
 ("updates/best-time-to-visit-gilgit-baltistan-2026/index.html", '<strong>Updated October 2026:</strong> we are now in the autumn part of the 2026 season, and the pattern below held.',
  '<strong>Updated December 2026:</strong> the 2026 season is over and winter has set in: snow closed Babusar on 15 October, and Deosai and Khunjerab are now off the tourist map until spring. The pattern below held all year.', 1),

 # ---------------- autumn foliage
 ("updates/hunza-autumn-foliage-2026/index.html", '<span>Updated October 2026</span>', '<span>Updated December 2026</span>', 1),
 ("updates/hunza-autumn-foliage-2026/index.html",
  '<strong>Updated October 2026:</strong> the colour season runs from late September through October, so if you are reading this in mid-October you are in the window now. The KKH through Hunza has reopened after the summer floods, but check the <a href="/status">road status</a> on the day you drive.',
  '<strong>Updated December 2026:</strong> the 2026 colour season is over. Plan for late September through October 2027, usually peaking around mid-October. Hunza is quiet and cold now; see <a href="/hunza/in-winter">Hunza in winter</a>, and check the <a href="/status">road status</a> on the day you drive.', 1),
 ("updates/hunza-autumn-foliage-2026/index.html",
  'Khunjerab is usually still open to visitors through October (it is officially open year-round for trade, but the practical tourist window ends around then, and landslides closed the Sost-Khunjerab road for a time in September 2026), but book ahead - autumn is increasingly popular.',
  'Khunjerab is usually still open to visitors through October (it is officially open year-round for trade, but the practical tourist window ends around then; in 2026 landslides closed the Sost-Khunjerab road for a time in September and snow stranded vehicles there in November), so book ahead - autumn is increasingly popular.', 1),

 # ---------------- flights
 ("updates/skardu-gilgit-flights-2026/index.html", '<span>Updated October 2026</span>', '<span>Updated December 2026</span>', 1),
 ("updates/skardu-gilgit-flights-2026/index.html", '<strong>Updated October 2026:</strong> PIA has been privately owned',
  '<strong>Updated December 2026:</strong> the winter timetable is thinner. For late December, schedules show about 11 Islamabad-Skardu flights a week (PIA about 4, Airblue about 5, AirSial about 2) and PIA flying Islamabad-Gilgit on ATR turboprops only a few days a week. Winter weather cancels more flights, so keep a road backup.<br><br><strong>October 2026:</strong> PIA has been privately owned', 1),

 # ---------------- is GB open
 ("updates/is-gilgit-baltistan-open-for-tourists-2026/index.html", '<span>Updated October 2026</span>', '<span>Updated December 2026</span>', 1),
 ("updates/is-gilgit-baltistan-open-for-tourists-2026/index.html",
  '<p><strong>Short answer: yes.</strong> As of October 2026 Gilgit-Baltistan is open to tourists, including foreign travellers.',
  '<p><strong>Short answer: yes.</strong> As of December 2026 Gilgit-Baltistan is open to tourists, including foreign travellers, but it is winter: Babusar closed with snow on 15 October, Deosai is snowbound and Khunjerab is not a practical tourist trip until spring.', 1),
 ("updates/is-gilgit-baltistan-open-for-tourists-2026/index.html",
  'The FCDO still advises against all travel on the KKH between Mansehra and Chilas. The real limits are seasonal',
  'The FCDO still advises against all travel on the KKH between Mansehra and Chilas, and Canada (October 2026) tells its citizens not to travel by road to Gilgit-Baltistan. The real limits are seasonal', 1),
 ("updates/is-gilgit-baltistan-open-for-tourists-2026/index.html",
  '<td>Snowbound November-May</td>', '<td>Snowbound November-May; no camping or seasonal hotels inside the park in 2026</td>', 1),
 ("updates/is-gilgit-baltistan-open-for-tourists-2026/index.html",
  'Yes. As of October 2026 GB is open to domestic and foreign tourists', 'Yes. As of December 2026 GB is open to domestic and foreign tourists', 2),

 # ---------------- safety page
 ("travel/is-gilgit-baltistan-safe/index.html", 'Safety &middot; Gilgit-Baltistan &middot; October 2026', 'Safety &middot; Gilgit-Baltistan &middot; December 2026', 1),
 ("travel/is-gilgit-baltistan-safe/index.html", '<span>Updated October 2026</span>', '<span>Updated December 2026</span>', 1),
 ("travel/is-gilgit-baltistan-safe/index.html", 'What the travel advisories say (October 2026)', 'What the travel advisories say (December 2026)', 1),
 ("travel/is-gilgit-baltistan-safe/index.html",
  '<li><strong>US:</strong> Pakistan as a whole is Level 3, "Reconsider Travel"; GB is not one of its Level 4 areas.</li>',
  '<li><strong>US:</strong> Pakistan as a whole is Level 3, "Reconsider Travel" (June 2026); GB is not one of its Level 4 areas, but Khyber Pakhtunkhwa is - and the KKH below Chilas and the Naran-Kaghan road both run through it.</li>\n'
  '<li><strong>Canada:</strong> "exercise a high degree of caution" in Pakistan, with a specific line for GB: clashes between protesters and security forces have occurred, and Canada advises its citizens not to travel by road to Gilgit-Baltistan (updated October 2026).</li>', 1),
 ("travel/is-gilgit-baltistan-safe/index.html", 'As of October 2026 the UK FCDO has no warning against travel to GB', 'As of December 2026 the UK FCDO has no warning against travel to GB', 2),

 # ---------------- Deosai guide
 ("deosai/index.html",
  'Most visitors do a day trip, but camping is strongly recommended.</td>',
  'Most visitors do a day trip. Camping inside the park was banned after a bear attack in September 2025, so plan to sleep in Skardu or on the Astore side unless the rules change.</td>', 1),
 ("deosai/index.html",
  '<tr><td>Camping</td><td>Allowed. Designated camping areas at Sheosar Lake and Bara Pani. No facilities. Bring everything. Campfire wood is not available - bring a gas stove.</td></tr>',
  '<tr><td>Camping</td><td>Not allowed at the moment. The GB government banned camping in the park after a brown bear injured a camper near Bara Pani in September 2025, and in December 2025 it banned seasonal hotels, camps and other commercial setups inside the park for the 2026 season. Check the current rules with the park office or your operator before planning a night on the plateau.</td></tr>', 1),
 ("deosai/index.html",
  'Pack meals for the day and overnight if camping.</td>',
  'The 2026 ban on commercial activity inside the park means you should pack all food and water for the day.</td>', 1),
 ("deosai/index.html",
  'The camping here is exceptional: no wind shelter, full sky exposure, no light pollution.</p>',
  'Camping here is currently banned (see Camping above).</p>', 1),

 # ---------------- stargazing / camping guides
 ("things-to-do/stargazing-gb/index.html",
  'The single best stargazing location in GB. Some guesthouse lights at Sheosar Lake - camp away from them.',
  'The single best stargazing location in GB, but camping inside the park was banned after a bear attack in September 2025 and seasonal hotels were banned for 2026, so for now it is an evening or day visit - check the current rules.', 1),
 ("things-to-do/camping-in-gb/index.html",
  '4,000m+ of open plateau between Skardu and Astore. Vast, flat, and utterly dark at night. Bring serious insulation - it freezes even in summer.',
  '4,000m+ of open plateau between Skardu and Astore. <strong>Camping inside the park is currently banned</strong> (since a bear attack in September 2025; seasonal hotels and camps were also banned for 2026), so check the rules before you plan a night here.', 1),
 ("things-to-do/camping-in-gb/index.html",
  'Popular options include the Deosai Plains, Fairy Meadows, the Rush Lake area',
  'Popular options include Fairy Meadows, the Rush Lake area', 2),
]

def run(apply=True):
    log = []
    for f, old, new, n in EDITS:
        p = os.path.join(ROOT, f)
        s = open(p, encoding="utf-8").read()
        c = s.count(old)
        if c != n:
            print(f"COUNT MISMATCH {c}!={n}: {f}: {old[:70]}"); continue
        s = s.replace(old, new)
        if apply: open(p, "w", encoding="utf-8").write(s)
        log.append({"file": f, "old": old, "new": new})
    return log

if __name__ == "__main__":
    log = run("--dry" not in sys.argv)
    print(len(log), "edits applied of", len(EDITS))
