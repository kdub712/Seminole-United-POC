"""Edit this file to update the site, then run:  python3 build.py
Everything a club admin is likely to change lives here."""

CLUB = {
    "name": "Seminole United",
    "legal": "Seminole Soccer Club Inc. dba Seminole United",
    "since": 1975,
    "phone": "407-321-5264",
    "email": "admin@seminole-united.com",
    "address": "1900 Seminole Soccer Loop, Sanford, FL 32771",
    "facebook": "https://facebook.com/SeminoleUnited",
    "instagram": "https://instagram.com/seminoleutd1975",
    "register_url": "https://app.playmetrics.com/signup?clubToken=TG9naW4tQ2x1Yi52MS0xNDctMTc5OTE2NjE3MXw3UngxeW5mNlRhMjlPYzlvQ2l6TUo4ckRtMjR2TjRqRWZQY0FWMllreFFRPQ==&program_id=130780",
    "playmetrics_home": "https://app.playmetrics.com/",
}

STATS = [
    ("1000+", "Players"),
    ("50+", "Competitive teams"),
    ("200+", "College commitments"),
    ("8", "Pro alumni"),
]

# ISO dates; past dates are dimmed automatically in the browser.
PLAY6 = {
    "ages": "U8 – U12, girls and boys, all skill levels",
    "dates": ["2026-12-12", "2026-12-19", "2027-01-16", "2027-01-23", "2027-01-30", "2027-02-06"],
    "times": "Each session is one hour, with games by the hour starting at 9:00 am. Some age groups may play Friday nights.",
    "weather": "Program Directors may cancel games for weather. Make-ups are not guaranteed and are at the Directors' discretion.",
}

LEGACY_CUP = {
    "deadline": "October 3",
    "deadline_date": "2026-10-03",
    "info_url": "https://sidelineeventmanagement.com/legacy-cup-2026",
}

# Club fees 2026-27: (group, [(program, price, note)])
FEES = [
    ("Senior Boys U13–U19", [
        ("MLS Next Homegrown", "$2,850", "11-month program"),
        ("MLS Next Academy", "$2,695", ""),
        ("NAL", "$2,295", ""),
        ("Elite Boys", "$1,895", ""),
    ]),
    ("Senior Girls U13–U19", [
        ("ECNL", "$2,850", ""),
        ("ECNL RL", "$2,650", ""),
        ("Elite Girls", "$1,895", ""),
    ]),
    ("Junior U6–U12", [
        ("Junior Boys", "$1,895", ""),
        ("Junior Girls", "$1,895", ""),
        ("Futures (boys and girls)", "$795", ""),
    ]),
]
FEE_NOTES = [
    "A non-refundable $500 deposit / acceptance fee is deducted from the full program cost.",
    "Installment plans of up to 6 months are available for the remaining balance.",
    "The season is 10 months: August 3, 2026 to May 10, 2027, with a winter break of about December 10 to January 9.",
    "Team fees are separate and vary by team and coach needs. Your team manager shares a detailed budget before the season starts.",
    "Players owe their share of all team fees, including events they miss. Club and team fees must both be current for a player to stay eligible.",
]

# (name, url). Leave url empty to show the name without a link.
LEAGUES = [
    ("MLS NEXT", "https://www.mlssoccer.com/mlsnext/"),
    ("ECNL", "https://theecnl.com/"),
    ("ECNL Regional League", "https://theecnl.com/"),
    ("NAL", "https://www.nationalacademyleague.com/"),
    ("Florida Academy League", ""),
    ("Florida Premier League", "https://usclubsoccer.org/florida-club-leagues-npl-division/"),
    ("CFPL", ""),
    ("GCF", "https://gcfsoccer.com/"),
    ("US Soccer", "https://www.ussoccer.com/"),
]

FACILITIES = [
    ("Seminole Soccer Complex", "1900 Seminole Soccer Loop, Sanford, FL 32771", "Home of the club"),
    ("Trotters Park", "2701 Lee Rd, Orlando, FL 32810", ""),
    ("Boombah Sports Complex", "3450 E Lake Mary Blvd, Lake Mary, FL 32746", ""),
    ("Sylvan Lake Park", "845 Lake Markham Rd, Sanford, FL 32771", ""),
]

# Social accounts: (name, handle shown, url, show_without_url)
# An entry with no url is hidden, unless show_without_url is True (then it shows as an unlinked icon).
# Urls that don't start with http open on this site (e.g. "blog.html").
SOCIAL = [
    ("Facebook", "@SeminoleUnited", "https://facebook.com/SeminoleUnited", False),
    ("Instagram", "@seminoleutd1975", "https://instagram.com/seminoleutd1975", False),
    ("X", "Coming soon", "", True),
    ("Blog", "Club news", "blog.html", False),
    ("YouTube", "Coming soon", "", True),
    ("TikTok", "", "", False),
]

# Blog posts, newest first. body is a list of paragraphs. Delete the sample once you have real posts.
BLOG_POSTS = [
    {"slug": "welcome", "title": "Welcome to the Seminole United blog", "date": "2026-12-18", "sample": True,
     "summary": "Club news, program updates and stories from the Seminole Soccer Complex will live here.",
     "body": ["This is a sample post showing how the blog looks. Replace it with your first real post.",
              "To add a post, add an entry to BLOG_POSTS in site_data.py with a slug, title, date, summary and body paragraphs, then rebuild."]},
]

# Social feed carousel.
# 1) Paste a JSON feed URL per platform below (e.g. a Behold.so feed for Instagram, or your own
#    endpoint that returns {"posts":[{"permalink","mediaUrl","caption","timestamp"}]} for Facebook).
#    Posts load live in the visitor's browser, newest first.
# 2) Or list posts by hand in POSTS. Entries marked sample=True show a "Sample" badge. Delete them once real posts exist.
FEEDS = {"instagram": "", "facebook": ""}
# ---- Social accounts and live-embed links (saved for later) ----
# Facebook page:   https://www.facebook.com/SeminoleUnited
# Instagram page:  https://www.instagram.com/seminoleutd1975
# Live embeds (not used right now, the carousel shows sample cards instead). To switch back, put these two lines
# at the top of POSTS and delete the sample cards:
#   {"platform": "facebook",  "url": FB_PAGE, "embed": FB_EMBED},
#   {"platform": "instagram", "url": IG_PAGE, "embed": IG_EMBED},
FB_PAGE = "https://www.facebook.com/SeminoleUnited"
FB_EMBED = ("https://www.facebook.com/plugins/page.php?href=" + FB_PAGE.replace(":", "%3A").replace("/", "%2F") +
            "&tabs=timeline&width=500&height=560&small_header=true&adapt_container_width=true&hide_cover=false&show_facepile=false")
IG_PAGE = "https://www.instagram.com/seminoleutd1975"
IG_EMBED = IG_PAGE + "/embed/"
POSTS = [
    {"platform": "facebook", "url": FB_PAGE, "img": "", "date": "", "sample": True,
     "caption": "Game-day photos and club announcements from Facebook will appear here."},
    {"platform": "instagram", "url": IG_PAGE, "img": "", "date": "", "sample": True,
     "caption": "Your latest Instagram posts will appear here, newest first."},
    {"platform": "facebook", "url": FB_PAGE, "img": "", "date": "", "sample": True,
     "caption": "Tryout news, schedules and event reminders show up in this carousel."},
    {"platform": "instagram", "url": IG_PAGE, "img": "", "date": "", "sample": True,
     "caption": "Add a feed URL in site_data.py to replace these sample cards with real posts."},
    {"platform": "facebook", "url": FB_PAGE, "img": "", "date": "", "sample": True,
     "caption": "Each card links back to the original post."},
]

# Coaches. group: boys / girls / gk (goalkeeping, both programs). director=True floats to the top.
# Bios are short paraphrases of the old site; photos are not included yet (cards show initials).
C_ = lambda name, role, group, teams, lic="", yrs="", bio="", director=False: dict(
    name=name, role=role, group=group, teams=teams, lic=lic, yrs=yrs, bio=bio, director=director)
COACHES = [
    C_("Petrut Bumbanac", "Boys Technical Director", "boys", "U19 MLS NEXT Homegrown; director of MLS NEXT Homegrown, Academy and NAL", director=True),
    C_("Jeremy Christie", "Girls Technical Director", "girls", "U19 and U17 ECNL", "USSF B", "2 yrs at club", "Former collegiate and European pro player, with six years coaching high school.", True),
    C_("Christian Eissele", "Girls Program Director", "girls", "U17, U16 and U15 ECNL", director=True),
    C_("Lucas Zicher", "MLS NEXT Assistant Director", "boys", "U15 MLS NEXT Homegrown and Academy", "USSF B", "2 yrs at club", "Previously worked in academy programs in New Jersey and elsewhere.", True),
    C_("Rich Aplin", "Junior Girls Director", "girls", "U14 and U13 ECNL; Pre-ECNL director", director=True),
    C_("Trey Himes", "Junior Boys Director", "boys", "Futures U8/U7; director of Pre-MLS, Pre-NAL and Pre-Elite", "USSF C, US Soccer GK C", "4 yrs at club", "College and semi-pro playing background.", True),
    C_("Jeremiah Hansen", "Goalkeeper Director", "gk", "Goalkeeping, boys and girls", "USSF C, German, UEFA B, referee", "First year", director=True),
    C_("Tom Traxler", "Recreational Program Director", "boys", "U19 MLS NEXT Academy", director=True),
    C_("Omar Arellano", "Coach", "boys", "U17 MLS NEXT Academy"),
    C_("Kol Bennett", "Coach", "boys", "U10 Pre-NAL, U10 Pre-Elite; goalkeepers", "USSF C", "2+ yrs at club", "Long high school and club coaching experience."),
    C_("Scott Betsinger", "Coach", "boys", "U16 MLS NEXT Academy and U16 NAL"),
    C_("Junior DaCosta", "Coach", "boys", "U13, U17 and U19 NAL", "USSF D", "2 yrs at club", "Former NCAA Division III player."),
    C_("Bri Ellsworth", "Coach", "girls", "U15 and U13 ECNL RL; U16 Elite", "USSF D in progress", "1 yr at club", "College playing background."),
    C_("Emily Gambill", "Coach", "girls", "Futures Girls U8/U7", "UEFA A", "First year", "Coach-education and youth-scouting experience in Turkiye."),
    C_("Ahmet Gun", "Coach", "boys", "U12 Pre-MLS and Pre-MLS 2; U10 Pre-MLS 2", "UEFA A", "2 yrs at club", "Experience with the Galatasaray Academy."),
    C_("Madison Jones", "Coach", "boys", "U8 Pre-MLS; U9 Pre-MLS 2", "UEFA C", "8 yrs at club", "Former professional player in England and Australia."),
    C_("Ali Kelesoglu", "Coach", "boys", "U17 and U13 MLS NEXT Homegrown"),
    C_("Jack Lyons", "Coach", "boys", "U11, U10 and U9 Pre-MLS", "USSF D", "First year", "Youth academy experience."),
    C_("Peter Meza", "Coach", "girls", "U12 and U11 Pre-ECNL", "Grassroots", "4 yrs at club", "Long coaching history."),
    C_("Sekai Mobley", "Coach", "boys", "U11 Pre-NAL and Pre-Elite"),
    C_("Casey O'Linn", "Coach", "boys", "U14 MLS NEXT Academy", "National C", "3 yrs at club", "Former NCAA Division I and PDL player."),
    C_("Mario Olarte", "Coach", "boys", "U13 MLS NEXT Academy"),
    C_("Neil Oyston", "Coach", "girls", "U17 and U14 ECNL RL", "", "3 yrs at club", "Extensive coaching history."),
    C_("Ozzie Quiroz", "Coach", "girls", "U9 Pre-ECNL RL", "", "1 yr at club", "Previously coached with several local programs."),
    C_("Brett Ramsey", "Coach", "girls", "U9 Pre-ECNL; U11 Pre-ECNL RL", "USSF D", "5 yrs at club", "Prior experience with the Orlando Pride."),
    C_("Adam Reardon", "Coach", "girls", "U19 and U16 ECNL RL", "", "", "Goalkeeping background."),
    C_("Jose Pepe Rodriguez", "Goalkeeper Coach", "gk", "Goalkeepers, boys and girls", "", "1 yr at club", "Collegiate and indoor professional playing background."),
    C_("Jordan Rowan", "Coach", "girls", "U10 Pre-ECNL", "USSF E", "5 yrs at club", "Long club and high school coaching history."),
    C_("Justin Sirianni", "Coach", "boys", "U12 Pre-NAL and Pre-Elite", "USSF C", "2 yrs at club", "Extensive coaching history in Central Florida."),
    C_("Enzo Velazquez", "Coach", "boys", "U15 and U14 NAL", "USSF D, NSCAA Premier", "1 yr at club", "More than 20 years coaching in the UK and USA."),
    C_("Chris Waugh", "Coach", "boys", "U11 Pre-MLS and Pre-MLS 2", "UEFA A", "2 yrs at club", "Former professional player."),
    C_("Fatih Yilmaz", "Coach", "boys", "U16 and U14 MLS NEXT Homegrown"),
]

# Team assignments: (program, director, [(age group, coaches)])
ROSTER_BOYS = [
    ("MLS NEXT Homegrown", "Petrut Bumbanac", [("U19 (2008/09)", "Petrut Bumbanac"), ("U17 (2010)", "Ali Kelesoglu"), ("U16 (2011)", "Fatih Yilmaz"), ("U15 (2012)", "Lucas Zicher"), ("U14 (2013)", "Fatih Yilmaz"), ("U13 (2014)", "Ali Kelesoglu")]),
    ("MLS NEXT Academy", "Petrut Bumbanac", [("U19 (2008/09)", "Tom Traxler"), ("U17 (2010)", "Omar Arellano"), ("U16 (2011)", "Scott Betsinger"), ("U15 (2012)", "Lucas Zicher"), ("U14 (2013)", "Casey O'Linn"), ("U13 (2014)", "Mario Olarte")]),
    ("NAL", "Petrut Bumbanac", [("U19 (2008/09)", "Junior DaCosta"), ("U17 (2010)", "Junior DaCosta"), ("U16 (2011)", "Scott Betsinger"), ("U15 (2012)", "Enzo Velazquez"), ("U14 (2013)", "Enzo Velazquez"), ("U13 (2014)", "Junior DaCosta")]),
    ("Pre-MLS", "Trey Himes", [("U12", "Ahmet Gun"), ("U11", "Chris Waugh"), ("U10", "Jack Lyons"), ("U9", "Jack Lyons"), ("U8", "Madison Jones")]),
    ("Pre-MLS 2", "Trey Himes", [("U12", "Ahmet Gun"), ("U11", "Chris Waugh"), ("U10", "Ahmet Gun"), ("U9", "Madison Jones")]),
    ("Pre-NAL", "Trey Himes", [("U12", "Justin Sirianni"), ("U11", "Jared Massey"), ("U10", "Kol Bennett"), ("U9", "To be announced")]),
    ("Pre-Elite", "Trey Himes", [("U11", "Sekai Mobley")]),
    ("Futures", "Trey Himes", [("U8/U7", "Trey Himes")]),
]
ROSTER_GIRLS = [
    ("ECNL", "Jeremy Christie and Christian Eissele", [("U19", "Jeremy Christie"), ("U17", "Jeremy Christie and Christian Eissele"), ("U16", "Christian Eissele"), ("U15", "Christian Eissele"), ("U14", "Rich Aplin"), ("U13", "Rich Aplin")]),
    ("ECNL RL", "Jeremy Christie and Christian Eissele", [("U19/U18", "Adam Reardon"), ("U17", "Neil Oyston"), ("U16", "Adam Reardon"), ("U15", "Bri Ellsworth"), ("U14", "Neil Oyston"), ("U13", "Bri Ellsworth")]),
    ("Elite", "Jeremy Christie and Christian Eissele", [("U16", "Bri Ellsworth")]),
    ("Pre-ECNL", "Rich Aplin", [("U12", "Peter Meza"), ("U11", "Peter Meza"), ("U10", "Jordan Rowan"), ("U9", "Brett Ramsey")]),
    ("Pre-ECNL RL", "Rich Aplin", [("U11", "Brett Ramsey"), ("U9", "Ozzie Quiroz")]),
    ("Futures", "", [("U8/U7", "Emily Gambill")]),
]

# Coach headshots (name -> file under img/coaches/). Coaches without an entry show initials.
PHOTOS = {
    "Bri Ellsworth": "img/coaches/bri-ellsworth.jpg",
    "Petrut Bumbanac": "img/coaches/petrut-bumbanac.jpg",
    "Jeremy Christie": "img/coaches/jeremy-christie.jpg",
    "Christian Eissele": "img/coaches/christian-eissele.jpg",
    "Lucas Zicher": "img/coaches/lucas-zicher.jpg",
    "Rich Aplin": "img/coaches/rich-aplin.jpg",
    "Trey Himes": "img/coaches/trey-himes.jpg",
    "Jeremiah Hansen": "img/coaches/jeremiah-hansen.jpg",
    "Scott Betsinger": "img/coaches/scott-betsinger.jpg",
    "Junior DaCosta": "img/coaches/junior-dacosta.jpg",
    "Jack Lyons": "img/coaches/jack-lyons.jpg",
    "Sekai Mobley": "img/coaches/sekai-mobley.jpg",
    "Mario Olarte": "img/coaches/mario-olarte.jpg",
    "Justin Sirianni": "img/coaches/justin-sirianni.jpg",
    "Tom Traxler": "img/coaches/tom-traxler.jpg",
    "Chris Waugh": "img/coaches/chris-waugh.jpg",
    "Fatih Yilmaz": "img/coaches/fatih-yilmaz.jpg"
}

# Team schedule links. Key = (program, age group without birth year), value = URL.
# Teams without an entry show no link. Example: ("MLS NEXT Academy", "U15"): "https://...",
SCHEDULES = {
    ("MLS NEXT Homegrown", a): f"https://mlsnexttracker.com/homegrown/seminole-united-{a.lower()}"
    for a in ("U19", "U17", "U16", "U15", "U14", "U13")
}
SCHEDULES.update({
    ("MLS NEXT Academy", a): f"https://mlsnexttracker.com/academy/seminole-united-{a.lower()}"
    for a in ("U19", "U17", "U16", "U15", "U14", "U13")
})
SCHEDULES.update({
    ("NAL", a): f"https://system.gotsport.com/org_event/events/55967/schedules?team={t}"
    for a, t in (("U19", 4157717), ("U17", 4157710), ("U16", 4157704), ("U15", 4157701), ("U14", 4157693), ("U13", 4157681))
})
_G = "https://system.gotsport.com/org_event/events/{}/schedules?team={}"
SCHEDULES.update({
    ("Pre-MLS", "U12"): _G.format(56084, 4158215),
    ("Pre-MLS", "U11"): _G.format(56084, 4158288),
    ("Pre-MLS", "U10"): _G.format(55573, 4348132),
    ("Pre-MLS 2", "U12"): _G.format(56084, 4158282),
    ("Pre-MLS 2", "U11"): _G.format(56084, 4348161),
    ("Pre-MLS 2", "U10"): _G.format(55573, 4134628),
    ("Pre-NAL", "U12"): _G.format(55573, 4134624),
    ("Pre-NAL", "U11"): _G.format(55573, 4134621),
    ("Pre-NAL", "U10"): _G.format(55573, 4134617),
})

# Board of Directors (from the old site's /board-of-directors page): (name, role)
BOARD = [
    ("Meg Bonos", "Chair"),
    ("Carlos Leach", "Vice Chair"),
    ("Judy Garber", "Board Member, Treasurer"),
    ("Scott Bates", "Board Member, Director of Facilities"),
    ("Joe Battista", "Board Member"),
    ("Phillip Gagnon", "Board Member"),
]
BOARD_EMAIL = "bod@seminole-united.com"
