"""Data for the Doomsday Ready app. Scores are editorial estimates (see SCORING)."""
from datetime import datetime

RELEASE = datetime(2026, 12, 18)          # US release
RELEASE_UK = "16 Dec 2026"
SEQUEL = "Avengers: Secret Wars · 17 Dec 2027"

SCORING = ("Score = direct story setup (0–50) + confirmed characters introduced (0–30) "
           "+ official weight (20 if on the Disney+ countdown list, 10 if widely recommended).")

TIERS = [(85, "Essential", "#ffc83d"), (70, "High", "#ff2e4d"),
         (55, "Recommended", "#ff6fae"), (0, "Optional", "#7c7a96")]


def tier(p):
    for cut, name, col in TIERS:
        if p >= cut:
            return name, col
    return TIERS[-1][1], TIERS[-1][2]


# id, title, short, year, kind, minutes, approx, setup, chars, official, character ids, why, clue
_T = [
 ("xm","X-Men","X-Men",2000,"Film",104,0,30,28,20,["xav","mag","cyc","mys"],
  "The cleanest entry to the legacy mutants: Xavier vs Magneto, plus Cyclops and Mystique, four returning X-Men.",
  "The first Doomsday trailer opens on a battered sign for Xavier's school; the Avengers clash with the X-Men inside the mansion."),
 ("x2","X2: X-Men United","X2",2003,"Film",134,0,18,20,20,["nc","xav","mag","cyc","mys"],
  "Introduces Nightcrawler and ends with Jean Grey's sacrifice, the last big loss this team carries.",
  "Test-screening chatter singles out Cyclops; X2 is where his story turns tragic."),
 ("fa","Captain America: The First Avenger","First Avenger",2011,"Film",124,0,18,18,20,["steve","peggy","bucky"],
  "Steve and Peggy's love story, which Doomsday picks up decades later.",
  "The final trailer shows Steve's quiet life with Peggy and a teenage son."),
 ("av","The Avengers","Avengers",2012,"Film",143,0,14,16,20,["steve","thor","loki","hulk"],
  "The original team dynamic and Loki's beginning as a villain.",
  "Mostly recapped by Endgame; watch for the feeling of the first assembly."),
 ("iw","Avengers: Infinity War","Infinity War",2018,"Film",149,0,38,22,20,["thor","hulk","bucky","strange","wanda","shuri","mbaku"],
  "Thanos wins and the Snap happens; the fractures still shape Thor, Banner and Bucky.",
  "Same directors and two-part shape: Doomsday leads into Secret Wars as Infinity War led into Endgame."),
 ("eg","Avengers Endgame: Encore","Endgame Encore",2026,"Re-release",185,1,50,28,20,["steve","peggy","thor","sam","bucky","loki","hulk","antman","doom","tva"],
  "The bridge into Doomsday: finishes Steve's arc and adds four scenes shot during Doomsday's production.",
  "Loki knocks on Steve and Peggy's door; Doom comes to 'collect' Banner; the TVA watches Earth-10005 collide with another Earth; Doom forges his mask."),
 ("loki","Loki (Seasons 1–2)","Loki",2021,"Series",600,1,44,18,20,["loki","tva"],
  "Explains the TVA, branching timelines and multiverse rules; Loki ends as the God of Stories.",
  "Mobius and the TVA appear in the Encore scenes; Loki visits Steve in his TVA suit."),
 ("wv","WandaVision","WandaVision",2021,"Series",350,1,14,10,10,["wanda"],
  "Wanda's grief and her becoming the Scarlet Witch.","Background for why Doom wants her power."),
 ("fws","The Falcon and the Winter Soldier","Falcon & WS",2021,"Series",300,1,12,18,10,["sam","bucky","walker","torres"],
  "How Sam took the shield, plus Bucky, John Walker and Joaquin Torres.","Sam is Captain America and Torres is Falcon now."),
 ("bw","Black Widow","Black Widow",2021,"Film",134,0,8,16,10,["yelena","red"],
  "Where Yelena and Red Guardian come from.","Yelena now leads the New Avengers."),
 ("sc","Shang-Chi and the Legend of the Ten Rings","Shang-Chi",2021,"Film",132,0,22,18,20,["shang","hulk","cm"],
  "Simu Liu's hero and the Ten Rings; the ending pulls him toward the Avengers.","The final trailer shows Shang-Chi arriving at Avengers Tower."),
 ("nwh","Spider-Man: No Way Home","No Way Home",2021,"Film",148,0,20,10,20,["spidey","strange"],
  "The first big multiverse breach and Strange's memory spell.","Brand New Day covers what matters now; optional."),
 ("mom","Doctor Strange in the Multiverse of Madness","Multiverse of Madness",2022,"Film",126,0,42,16,20,["strange","wanda","wong","xav"],
  "Defines incursions (colliding universes) and leaves Wanda buried under Mount Wundagore.",
  "VisionQuest's Doom scene continues straight from its ending."),
 ("wf","Black Panther: Wakanda Forever","Wakanda Forever",2022,"Film",161,0,28,26,20,["shuri","mbaku","namor"],
  "Shuri becomes Black Panther; introduces Namor, Namora and Attuma, all returning.","The Wakanda–Talokan truce looks fragile in the teaser."),
 ("lt","Thor: Love and Thunder","Love & Thunder",2022,"Film",119,0,10,16,10,["thor","love"],
  "Thor's last film, where he adopts Love, confirmed for Doomsday.","Thor fights Doom in the trailer."),
 ("qm","Ant-Man and the Wasp: Quantumania","Quantumania",2023,"Film",125,0,12,16,10,["antman","cassie"],
  "Where Scott and Cassie Lang left off.","Both Langs are in the cast."),
 ("mv","The Marvels","The Marvels",2023,"Film",105,0,24,14,10,["cm","beast"],
  "Captain Marvel's last outing; post-credits puts Monica in the Fox X-Men world with Beast.","Strange names 'Danvers' as a Doom target."),
 ("dw","Deadpool & Wolverine","Deadpool & Wolverine",2024,"Film",128,0,26,14,20,["gambit","tva"],
  "Gambit's debut, the Void, and how universe-hopping works.","Tatum's Gambit is confirmed; Reynolds and Jackman are not."),
 ("bnw","Captain America: Brave New World","Brave New World",2025,"Film",118,0,22,16,20,["sam","torres"],
  "Sam takes the mantle, Torres becomes Falcon, adamantium arrives.","Samuel Sterns warns that other Earths are coming."),
 ("tb","Thunderbolts*","Thunderbolts*",2025,"Film",127,0,44,28,20,["yelena","bucky","walker","red","ghost","sentry","ff"],
  "Forms the New Avengers: Yelena, Bucky, U.S. Agent, Ghost, Red Guardian and Sentry.",
  "Post-credits: a fight over the 'Avengers' name, and the Fantastic Four's ship arriving."),
 ("ff","The Fantastic Four: First Steps","Fantastic Four",2025,"Film",115,0,48,28,20,["ff","doom"],
  "Introduces the Earth-828 family and gives Doom his first appearance.","Mid-credits: Doom appears beside baby Franklin."),
 ("bnd","Spider-Man: Brand New Day","Brand New Day",2026,"Film",130,1,46,18,10,["spidey","hulk","strange","wong","cm","doom"],
  "Brings Banner back; the December re-release adds a scene with Doctor Strange and Wong.",
  "Strange warns the multiverse is collapsing and Doom is hunting Banner and Danvers, then Doom arrives."),
 ("vq","VisionQuest (finale)","VisionQuest",2026,"Series",60,1,48,18,10,["wanda","doom"],
  "Its finale's second post-credits scene shows Doom digging Wanda out of Mount Wundagore.",
  "Released 10 Nov 2026; the finale alone covers the tie-in (≈1 h)."),
]

TITLES = []
for r in _T:
    d = dict(zip(["id","t","short","y","k","min","approx","s","c","o","ch","why","clue"], r))
    d["p"] = d["s"] + d["c"] + d["o"]
    d["tier"], d["col"] = tier(d["p"])
    TITLES.append(d)
BY_ID = {t["id"]: t for t in TITLES}
STORY_ORDER = [t["id"] for t in TITLES]

TEAMS = {"Villain":"#39ff88","Avengers":"#ff2e4d","New Avengers":"#a9b4c2","Wakanda & Talokan":"#a66bff",
         "Fantastic Four":"#2f8cff","X-Men":"#ffc83d","Taken by Doom":"#22d39a","Wild cards":"#ff6fae"}

_C = [
 ("doom","Doctor Doom","Robert Downey Jr.","Villain","Unknown"),
 ("steve","Steve Rogers","Chris Evans","Avengers","616"),
 ("peggy","Peggy Carter","Hayley Atwell","Avengers","616"),
 ("thor","Thor","Chris Hemsworth","Avengers","616"),
 ("love","Love","India Rose Hemsworth","Avengers","616"),
 ("sam","Sam Wilson / Captain America","Anthony Mackie","Avengers","616"),
 ("torres","Joaquin Torres / Falcon","Danny Ramirez","Avengers","616"),
 ("antman","Scott Lang / Ant-Man","Paul Rudd","Avengers","616"),
 ("cassie","Cassie Lang","Kathryn Newton","Avengers","616"),
 ("shang","Shang-Chi","Simu Liu","Avengers","616"),
 ("loki","Loki","Tom Hiddleston","Avengers","TVA"),
 ("tva","Mobius & the TVA","Owen Wilson","Avengers","TVA"),
 ("yelena","Yelena Belova","Florence Pugh","New Avengers","616"),
 ("bucky","Bucky Barnes","Sebastian Stan","New Avengers","616"),
 ("walker","John Walker / U.S. Agent","Wyatt Russell","New Avengers","616"),
 ("red","Red Guardian","David Harbour","New Avengers","616"),
 ("ghost","Ghost","Hannah John-Kamen","New Avengers","616"),
 ("sentry","Bob / Sentry","Lewis Pullman","New Avengers","616"),
 ("shuri","Shuri / Black Panther","Letitia Wright","Wakanda & Talokan","616"),
 ("mbaku","M'Baku","Winston Duke","Wakanda & Talokan","616"),
 ("namor","Namor, Namora & Attuma","Tenoch Huerta Mejía + others","Wakanda & Talokan","616"),
 ("ff","The Fantastic Four","Pascal, Kirby, Quinn, Moss-Bachrach","Fantastic Four","828"),
 ("xav","Professor X","Patrick Stewart","X-Men","10005"),
 ("mag","Magneto","Ian McKellen","X-Men","10005"),
 ("cyc","Cyclops","James Marsden","X-Men","10005"),
 ("mys","Mystique","Rebecca Romijn","X-Men","10005"),
 ("nc","Nightcrawler","Alan Cumming","X-Men","10005"),
 ("beast","Beast","Kelsey Grammer","X-Men","10005"),
 ("gambit","Gambit","Channing Tatum","X-Men","Void"),
 ("hulk","Bruce Banner / Hulk","Mark Ruffalo · set up","Taken by Doom","616"),
 ("wanda","Wanda / Scarlet Witch","Elizabeth Olsen · set up","Taken by Doom","616"),
 ("strange","Doctor Strange","Benedict Cumberbatch · set up","Taken by Doom","616"),
 ("wong","Wong","Benedict Wong · set up","Taken by Doom","616"),
 ("cm","Captain Marvel","Brie Larson · named target","Taken by Doom","616"),
 ("spidey","Spider-Man","Tom Holland · not confirmed","Wild cards","616"),
]
CHARS = [dict(zip(["id","n","a","tm","e"], c)) | {"col": TEAMS[c[3]]} for c in _C]
CHAR_BY_ID = {c["id"]: c for c in CHARS}


def titles_for(cid):
    return sorted([t for t in TITLES if cid in t["ch"]], key=lambda t: -t["p"])


EARTHS = [
 ("Earth-616", "#ff2e4d", "The main MCU: Avengers, New Avengers, Wakanda and Talokan."),
 ("Earth-828", "#2f8cff", "The Fantastic Four's retro-future world, where Doom first appears."),
 ("Earth-10005", "#ffc83d", "The Fox X-Men films; Encore shows it colliding with another Earth."),
 ("TVA", "#39ff88", "Outside time, guarding the timelines; Loki holds them together."),
]

CONFIRMED = [
 "Robert Downey Jr. plays Victor von Doom; Kevin Feige has said he is not a Tony Stark variant.",
 "Steve Rogers returns; the final trailer (23 Nov) shows his life with Peggy and a teenage son.",
 "Trailers show Avengers vs X-Men at the X-Mansion and Doom unleashing Sentinels.",
 "Tie-in scenes show Doom taking Banner (Encore), waking Wanda (VisionQuest) and arriving for Strange and Wong (Brand New Day re-release).",
 "The Fantastic Four of Earth-828 and six legacy Fox X-Men are in the official cast.",
]

PREDICTIONS = [  # editorial estimates, not studio information
 ("Steve Rogers is the emotional lead", 85, "Two teasers and the final trailer centre on him."),
 ("Ends on a cliffhanger into Secret Wars", 85, "First half of a two-part finale."),
 ("Strange and Captain Marvel appear", 80, "The Brand New Day scene names Danvers and shows Doom arriving."),
 ("Wanda fights on Doom's side for a while", 70, "VisionQuest shows him claiming her power."),
 ("At least one long-serving hero dies", 60, "Russo team-ups have a record of real losses."),
 ("Tom Holland's Spider-Man appears", 35, "His tracker places him in space; not in the cast."),
 ("Hugh Jackman's Wolverine appears", 25, "Unconfirmed, but the X-Men story leaves room."),
 ("Doom is a Tony Stark variant", 10, "Feige has said no."),
]

SOURCES = [
 ("Disney: Avengers: Doomsday", "https://movies.disney.com/avengers-doomsday"),
 ("The Ringer: The real Doomsday watch guide", "https://www.theringer.com/2026/12/04/marvel/the-real-avengers-doomsday-watch-guide-mcu-marvel"),
 ("TheWrap: Endgame Encore's new footage", "https://www.thewrap.com/creative-content/movies/whats-in-avengers-endgame-encore-new-footage-doomsday/"),
 ("Nerdist: Brand New Day re-release scene", "https://nerdist.com/article/spider-man-brand-new-day-rerelease-post-credits-scene-explained/"),
 ("IBTimes: VisionQuest finale scene", "https://www.ibtimes.co.uk/doctor-doom-awakens-scarlet-witch-visionquest-finale-1831639"),
 ("Tatler Asia: Doomsday cast by faction", "https://www.tatlerasia.com/lifestyle/entertainment/avengers-doomsday-cast"),
 ("GamesRadar: Runtime", "https://www.gamesradar.com/entertainment/marvel-movies/avengers-doomsday-directors-explain-why-the-runtime-isnt-a-3-hour-epic-like-endgame/"),
]
