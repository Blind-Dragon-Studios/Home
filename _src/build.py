"""Builds the studio site: python _src/build.py   (GitHub Pages skips folders that start with an underscore)"""
import html, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SITE = "https://blind-dragon-studios.tech/"
V = "4"
ASH = "3.1.0"
ITCH = "https://blind-dragon-studios.itch.io/"
SETUP = f"https://github.com/BMKoscak/the-ash-bell/releases/download/v{ASH}/TheAshBell-{ASH}-Setup.exe"
DISCORD = "https://discord.gg/CJMfgnqaxA"


def page(path, title, desc, body, image, cls="", up="", ld=None, preload="", flood=""):
    style = f' style="--flood:{flood}"' if flood else ""
    url = SITE + path
    out = f"""<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0a1011">
<link rel="icon" type="image/png" href="{up}assets/img/favicon-64.png">
<link rel="apple-touch-icon" href="{up}assets/img/icon-256.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Blind Dragon Studios">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{image}">
<meta name="twitter:card" content="summary_large_image">
{preload}<link rel="preload" as="font" type="font/woff2" href="{up}assets/fonts/cinzel.woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/css/bds.css?v={V}">
<script>document.documentElement.className='js'</script>
<script defer src="{up}assets/js/bds.js?v={V}"></script>
{'<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' if ld else ''}
</head>
<body class="{cls}"{style}>
<a class="skip" href="#main">Skip to the games</a>
<header class="bar">
<a class="home" href="{up or './'}"><img src="{up}assets/img/icon-256.png" alt="" width="34" height="34">Blind Dragon Studios</a>
<a href="{up}#games">Games</a><a class="opt" href="{up}#studio">Studio</a><a href="{DISCORD}">Discord</a>
</header>
<main id="main">
{body}
</main>
<footer><span>© 2026 Blind Dragon Studios, Slovenia</span><a href="{ITCH}">itch.io</a><a href="https://github.com/Blind-Dragon-Studios">GitHub</a><a href="{DISCORD}">Discord</a><a href="https://thebenn.me/">The Benn</a></footer>
</body>
</html>
"""
    f = ROOT / path
    f = f / "index.html" if path.endswith("/") or not path else f
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(out, encoding="utf8", newline="\n")
    print(f.relative_to(ROOT))


def film(up, file, poster, name, time, cc=""):
    c = f' data-cc="{up}assets/video/{cc}.vtt?v={V}"' if cc else ""
    return f'<a class="film" id="{"making-of" if cc else "trailer"}" href="{up}assets/video/{file}.mp4?v=3.1" data-name="{name}"{c}><img src="{up}assets/film/{poster}.webp?v={V}" alt="" loading="lazy" decoding="async"><span><i></i><b>{name}<small>{time}</small></b></span></a>'


def films(up):
    return ('<div class="films">' + film(up, "the-ash-bell-trailer", "trailer", "The trailer", "2:45") + film(up, "the-making-of-the-ash-bell", "making-of", "How it was made", "5:49", "the-making-of-the-ash-bell") + "</div>")


def cards(games, up, cls=""):
    return f'<ul class="cards {cls}">' + "".join(f'<li><a href="{up}games/{g["id"]}/"><img src="{up}{g["img"]}" alt="" loading="lazy" decoding="async"><span><b>{g["name"]}</b>{g["kind"]}</span></a></li>' for g in games) + "</ul>"


# ------------------------------------------------------------------ the smaller games: a line on the shelf and a page each
G = "assets/img/games/"
GAMES = [
    dict(id="homing", name="HOMING", kind="Story adventure, Windows, early build", flood="#4a2c12", accent="#ffc265", img=G + "homing-hero.webp", img2=G + "homing-route9.webp",
         line="Seven cassette tapes. Three days. Route 9.",
         text="October 1996. June Calloway is nineteen when a padded envelope arrives with her estranged brother's voice on a cassette and a pencil map of the highway. She follows six more tapes from Harrow's Ford, Ohio to rain-soaked Port Calder. Every detour costs time, and time decides how much of a goodbye she gets.",
         facts=["Seven tapes and six memory fragments", "Timed dialogue where saying nothing is an answer", "Driving through fog and storm", "Four endings", "The free early build runs 30 to 40 minutes"],
         go=("Get it on itch.io", ITCH + "homing"), more=("Tell us which ending you got", DISCORD)),
    dict(id="whispering-stalker", name="The Whispering Stalker of Oakhaven", kind="Stealth horror, Windows demo", flood="#10233a", accent="#ffa24d", img=G + "night-stalker-clean.webp", img2=G + "night-stalker-porch.webp",
         line="October 31st. Timmy never came home.",
         text="Patient 1031 is out of Northridge Asylum and your little brother went trick-or-treating down Elm Street. Take a flashlight and a handful of candy through the suburb, the forest and the cemetery. You can't fight the Stalker. You can hide, distract and blind him, and he learns how you play.",
         facts=["First-person stealth", "A suburb, a forest and a cemetery", "A hunter that adapts to your habits", "54 MB, nothing to install"],
         go=("Download the demo", "https://github.com/BMKoscak/Halloween-Night-Stalker/releases/latest"), more=("Controls and details", "https://github.com/BMKoscak/Halloween-Night-Stalker")),
    dict(id="motorworks", name="Motorworks: Halloween Edition", kind="Car factory and open town, browser", flood="#46121c", accent="#ff8a5c", img=G + "motorworks-clean.webp", img2=G + "motorworks-cinema.webp",
         line="Build it on the line. Drive it through the fog.",
         text="Stamp the panels, fit the powertrain and paint your car on a working assembly line. Then take it out into a foggy little town with a drive-in, a drag strip, police with nothing better to do, and a phantom hearse.",
         facts=["Station-by-station car building", "An open town, day and night", "Voiced characters", "Plenty of secrets"],
         go=("Play in your browser", "https://thebenn.me/motorworks-halloween/"), more=("Source", "https://github.com/BMKoscak/motorworks-halloween")),
    dict(id="chains-of-hera", name="Chains of Hera", kind="Action adventure, browser", flood="#12406b", accent="#ffe08a", img=G + "chains-of-hera-clean.webp", img2=G + "chains-of-hera-olympus.webp",
         line="The Labours of Heracles, as 1998 would have made them.",
         text="Fight the Nemean Lion, the Hydra and the Minotaur across six chapters, from burning Thebes through the Labyrinth and the Underworld to the top of Olympus, and break Zeus out of his chains.",
         facts=["Six chapters, three great bosses", "A true late-90s low-poly look", "Voiced dialogue", "Widescreen if you want it"],
         go=("Play in your browser", "https://thebenn.me/Chains-of-Hera/"), more=("Source", "https://github.com/BMKoscak/Chains-of-Hera")),
    dict(id="serpent-seas", name="Serpent Seas", kind="Learn Python at sea, browser", flood="#0c4a4f", accent="#ffd27a", img=G + "serpent-seas.webp",
         line="Learn Python on the high seas.",
         text="Sail between 14 islands and write real Python in your browser, from your first print() all the way to classes. The wind only blows if your code runs. In English and Slovenian.",
         facts=["14 islands and 81 lessons", "Real Python, no install", "English and Slovenian"],
         go=("Set sail", "https://thebenn.me/serpent-seas/")),
    dict(id="touchline-manager", name="Touchline Manager 26/27", kind="Football management, browser", flood="#123a8a", accent="#ffe34d", img=G + "touchline-manager.webp",
         line="A football manager that is as quick as they used to be.",
         text="Pick a club from 26 divisions, PrvaLiga included, set out your team with and without the ball, and listen to two commentators talk over your mistakes. An unofficial fan project, not affiliated with any league, club or publisher.",
         facts=["26 divisions and 403 clubs", "Spoken match commentary", "Transfers, contracts, training and the sack", "Season after season"],
         go=("Kick off", "https://blind-dragon-studios.github.io/touchline-manager/"), more=("GitHub", "https://github.com/Blind-Dragon-Studios/touchline-manager")),
    dict(id="cerebrum-the-sequence", name="Cerebrum: The Sequence", kind="Logic puzzles, browser", flood="#0b2b45", accent="#4fd8ff", img=G + "cerebrum.webp",
         line="2, 4, 8, 16, and then it stops being kind.",
         text="More than a hundred sequences, codes and riddles, from simple sums to binary. Five mistakes and the system reboots.",
         facts=["Over 100 levels", "Hints, if your pride allows", "Keeps your place"],
         go=("Play in your browser", SITE + "games/cerebrum/")),
    dict(id="halloween-haunt", name="Halloween Haunt: Candy Quest", kind="Top-down exploring, Python, beta", flood="#4b1c4a", accent="#ff9a3d", img=G + "candy-quest.webp",
         line="Fifteen sweets a night, and the ghosts can count.",
         text="Five haunted levels in a ghost costume: collect candy, solve the church puzzles, dig up the cemetery and get home before the town gets darker and the ghosts multiply.",
         facts=["Five levels and a tutorial", "Night falls as you play", "Runs on Python and Pygame"],
         go=("Get the game", "https://github.com/BMKoscak/Halloween-Haunt-Candy-Quest")),
    dict(id="jungle-escape", name="Jungle Escape", kind="Platformer, Python, open source", flood="#174a24", accent="#ffd94d", img=G + "jungle-escape.webp",
         line="One crashed plane, three jungles.",
         text="A pilot comes down in the jungle and has to find enough of the plane to leave again. Three levels, full controller support, and MIT-licensed code you can take apart.",
         facts=["Three jungle levels", "Keyboard or controller", "MIT licensed"],
         go=("Get the game", "https://github.com/BMKoscak/2d-platformer_pygame")),
    dict(id="pixel-riddle-arcade", name="Pixel Riddle Arcade", kind="Logic riddles, Python, open source", flood="#1f5fa8", accent="#ffe07a", img=G + "pixel-riddle.webp",
         line="The fox, the rabbit, the cabbage and you.",
         text="Three riddles older than anybody you know, drawn in pixels: the river crossing, the torch bridge and the water jugs.",
         facts=["Three classic puzzles", "One arcade launcher", "Pure Python, nothing else to install"],
         go=("Get the game", "https://github.com/BMKoscak/Puzzle-games")),
]

# ------------------------------------------------------------------ home
page("", "Blind Dragon Studios | The Ash Bell, Bleedwood, Hell or Low Water",
     "An independent game studio from Slovenia. Play The Ash Bell, a free occult western, Bleedwood, co-op folk horror for one to four, and a dozen more games.",
     f"""<h1 class="skip">Blind Dragon Studios</h1>
<section class="open" id="the-ash-bell"><img src="assets/film/opening.webp?v={V}" alt="A rider on a painted horse rears up in the desert at dusk" fetchpriority="high"><video data-src="assets/film/opening.mp4?v={V}" muted loop playsinline preload="none" tabindex="-1" aria-hidden="true"></video>
<button class="hush" type="button">Pause the film</button>
<div class="lead"><div><h2><img class="logo" src="assets/film/ash-bell-logo.webp" alt="The Ash Bell" width="1000" height="594"></h2>
<p>A free occult western for Windows. Ten chapters, ten bosses, two endings and one revolver.</p>
<div class="acts"><a class="go" href="{ITCH}the-ash-bell">Play it free</a><a class="more" href="ash-bell/">See the game</a></div></div>
{films("")}</div></section>

<section class="colt" id="bleedwood"><img style="object-position:54% 50%" src="{G}bleedwood-door.webp" alt="A lit doorway stands on a wet forest road, with an antlered figure in front of it" loading="lazy"><div>
<h2><img class="logo" src="{G}bleedwood-logo.webp" alt="Bleedwood" width="1000" height="208"></h2><p class="lede">Out now for Windows. Four cursed locals, one warm house, one bad road. Co-op folk horror for one to four players.</p>
<div class="acts"><a class="go" href="{ITCH}bleedwood">Get it on itch.io</a><a class="more" href="bleedwood/">Watch the trailer</a></div><p class="small-print">Name your own price. For adults: blood, gore and sudden loud noise.</p></div></section>

<section class="colt" id="hell-or-low-water"><img src="{G}hell-or-low-water-street.webp" alt="The main street of Plenty in low golden sun, with brick shops, power lines and mountains behind" loading="lazy"><div>
<h2><img class="logo" style="width:min(380px,66vw)" src="{G}hell-or-low-water-logo.webp" alt="Hell or Low Water" width="900" height="765"></h2><p class="lede">Our next game: an open-world crime story on a lake that is running dry. Everyone who ever sank something in it wants it back first.</p>
<div class="acts"><a class="go" href="hell-or-low-water/">See the game</a><a class="more" href="{DISCORD}">Follow it on Discord</a></div><p class="small-print">In development for Windows. Picture taken in the game.</p></div></section>

<section class="pair" aria-label="More of our bigger games">
<article id="vaultsworn"><img src="{G}vaultsworn-wheat.webp" alt="The Slayer in a field of golden wheat under a red sky" loading="lazy"><div><h2>Vaultsworn</h2><p>Nine seals and one blade. Action you can play with a single hand.</p>
<div class="acts"><a class="go" href="vaultsworn/">See the game</a><a class="more" href="https://github.com/Blind-Dragon-Studios/Vaultsworn/releases/latest">Download for Windows</a></div></div></article>
<article id="island-mystery"><img src="{G}island-mystery-dusk.webp" alt="Port Montego beneath the island volcano" loading="lazy"><div><h2>Island Mystery</h2><p>Four murders on one Caribbean island, and nobody is telling you all of it.</p>
<div class="acts"><a class="go" href="island-mystery/">Meet the suspects</a><a class="more" href="{ITCH}island-mystery">Get it on itch.io</a></div></div></article>
</section>

<section class="pad" id="games"><h2>Ten more games</h2>
{cards(GAMES, "", "mosaic")}</section>

<section class="studio" id="studio"><img src="{G}bds-emblem.webp" alt="The studio emblem, a dragon coiled in a stone ring" loading="lazy"><div>
<h2>Small studio, big atmosphere</h2>
<p class="lede">Blind Dragon Studios is an independent studio in Slovenia, founded by The Benn. We would sooner unsettle you with a quiet porch than a loud noise, and we share most of what we build.</p>
<p>The next studio update goes out on Discord on <span id="next">the 5th</span>.</p>
<div class="acts"><a class="go" href="{DISCORD}">Join the Discord</a><a class="more" href="{ITCH}">Follow on itch.io</a></div>
</div></section>""",
     "assets/film/street.jpg", cls="home-page",
     preload=f'<link rel="preload" as="image" href="assets/film/opening.webp?v={V}">\n',
     ld={"@context": "https://schema.org", "@type": "Organization", "name": "Blind Dragon Studios", "alternateName": "BDS", "url": SITE, "logo": SITE + "assets/img/icon-256.png",
         "founder": {"@type": "Person", "name": "The Benn", "url": "https://thebenn.me/"}, "sameAs": [ITCH, "https://github.com/Blind-Dragon-Studios", DISCORD]})

# ------------------------------------------------------------------ The Ash Bell
CH = [("street", "The Ash Bell", "The chapel bell rang by itself, and the dead came back into the street."), ("mine", "The Red Vein", "Something knocked back from under the chapel floor."),
      ("fires", "Lights in Red Hollow", "Every lamp is out. Light the signal fires, and see who is digging on Boot Hill."), ("cinder", "Cinder Rest", "A whole town, buried in ash, and somebody still lights its candles."),
      ("choir", "The Choir", "Lanterns in procession. Under the hoods are faces from home."), ("lamps", "Sandoval's Confession", "The priest knows what the town was built on. The Choir comes for him tonight."),
      ("train", "Number Nine", "It went into Coffin Creek with forty-three aboard. It has run every night since."), ("foundry", "The Foundry", "Somebody still pays for bells, and the night shift has been dead since August."),
      ("saltwell", "Saltwell", "Every lamp lit, everyone polite. They died eleven years ago."), ("greatbell", "The Great Bell", "Every bell on the line answers to this one.")]
BO = [("marshal", "The Cinder Marshal"), ("foreman", "The Foreman"), ("undertaker", "The Undertaker"), ("deacon", "The Deacon"), ("cantor", "The Cantor"),
      ("precentor", "The Precentor"), ("conductor", "The Conductor"), ("smelter", "The Smelter"), ("mayor", "The Mayor"), ("bellwright", "The Bellwright")]
R = "I II III IV V VI VII VIII IX X".split()
DO = [("mount", "Eli's hands on the saddle as he climbs up", "Mount up", "Hand on the horn, boot in the stirrup, and you can shoot from up there."),
      ("bounty", "Two dead brothers walk toward the gun", "Hunt the wanted", "Six papers hang at the way station. Every one of the six fights in a way of their own."),
      ("till", "A hand pulls open the drawer of a cash register", "Go through the drawers", "Tills, trunks, stoves and a sheriff's safe. The town is past minding."),
      ("ladder", "Hands on the rungs of the water tower", "Climb", "Ladders, crates and the step of a moving train."),
      ("powder", "A powder round bursts on Main Street", "Load something else", "Silver goes through two. Rock salt stops one cold. Powderheads make a mess."),
      ("dog", "The town dog has his ears scratched", "Pet the dog", "His name is Deputy. He has seen things too.")]
page("ash-bell/", "The Ash Bell | Free occult western shooter for Windows",
     "The Ash Bell is a free first-person occult western for Windows: ten chapters, ten bosses, two endings, a haunted train and an open desert to ride.",
     f"""<section class="open"><img src="../assets/film/street.webp?v={V}" alt="Two gunmen face each other on Main Street below the chapel" fetchpriority="high"><video data-src="../assets/film/street.mp4?v={V}" muted loop playsinline preload="none" tabindex="-1" aria-hidden="true"></video>
<div><h1><img class="logo" src="../assets/film/ash-bell-logo.webp" alt="The Ash Bell" width="1000" height="594"></h1>
<p>Arizona Territory, 1891. Your sister's letter came three days late, the chapel bell is ringing with nobody at the rope, and you have a Colt.</p>
<div class="acts"><a class="go" href="{SETUP}">Download the installer</a><a class="more" href="{ITCH}the-ash-bell">Find it on itch.io</a></div><p class="small-print">Free. Windows, 64-bit. A 5 MB installer that fetches the rest, about 2.8 GB.</p></div></section>

<section class="pad" id="watch"><h2>Watch</h2>
{films("../")}</section>

<section class="colt"><img src="../assets/film/colt.webp?v={V}" alt="An engraved Colt with ivory grips on the gunsmith's bench" loading="lazy">
<div><h2>One revolver</h2><p class="lede">There is no arsenal. There is a Colt Single Action Army, and you load it one round at a time through the gate while something walks toward you. At Wren's bench it comes apart: barrels, cylinders, hammers, grips, finishes, engraving, and your own name along the barrel. Some of the best parts can't be bought, only found.</p></div></section>

<section class="pad"><h2>Ten chapters</h2><ol class="chapters">
{"".join(f'<li><h3><button type="button"><small>{R[i]}</small>{n}</button></h3><p>{t}</p><img src="../assets/film/ch_{f}.webp?v={V}" alt="" loading="lazy"></li>' for i, (f, n, t) in enumerate(CH))}
</ol></section>

<section class="pad"><h2>Ten bosses</h2><p class="lede">Each one fights in three stages, and there is less of the man in every one of them.</p><ul class="bosses">
{"".join(f'<li><img src="../assets/film/boss_{f}.webp?v={V}" alt="" loading="lazy"><b>{n}</b></li>' for f, n in BO)}
</ul></section>

<section class="pad"><h2>With your own hands</h2><ul class="hands">
{"".join(f'<li><img src="../assets/film/do_{f}.webp?v={V}" alt="{a}" loading="lazy"><h3>{n}</h3><p>{t}</p></li>' for f, a, n, t in DO)}
</ul></section>

<section class="ring" id="bell"><img src="../assets/film/nave.webp?v={V}" alt="The chapel in Red Hollow, candles lit" loading="lazy"><div>
<div><h2>A place to be in</h2><p class="lede">Ride across 1.6 kilometres of open desert. Walk into the saloon, the hotel, the gunsmith's and the store and talk to whoever is left. Follow the desert spirits, find the bell notes. Choose Story, Tense or Grim. How it ends is up to you, and nobody will tell you when you are deciding.</p>
<div class="acts"><a class="go" href="{SETUP}">Download the installer</a><button class="more" id="ring" type="button" data-toll="../assets/film/toll.mp3">Ring the bell</button><a class="more" href="https://github.com/BMKoscak/the-ash-bell">Source on GitHub</a></div><p id="rung" role="status"></p></div>
<ul class="facts"><li>Every line voiced, with 27 pieces of music</li><li>60 frames a second on High at 1080p with an RTX 3060 Ti</li><li>Settings from Low to Ultra, with upscaling for older cards</li><li>Keyboard and mouse, or a controller</li><li>Needs a graphics card with Vulkan or DirectX 12</li></ul></div></section>""",
     "assets/film/street.jpg", cls="ashbell page-ash", up="../",
     preload=f'<link rel="preload" as="image" href="../assets/film/street.webp?v={V}">\n',
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "The Ash Bell", "url": SITE + "ash-bell/", "image": SITE + "assets/film/street.jpg",
         "description": "A free first-person occult western for Windows with ten chapters, ten bosses and two endings.", "genre": ["Shooter", "Horror", "Western"], "gamePlatform": "Windows", "operatingSystem": "Windows 10, Windows 11",
         "softwareVersion": ASH, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"}, "author": {"@type": "Organization", "name": "Blind Dragon Studios", "url": SITE},
         "sameAs": [ITCH + "the-ash-bell", "https://github.com/BMKoscak/the-ash-bell"]})

# ------------------------------------------------------------------ Bleedwood, out since December 31, 2026
page("bleedwood/", "Bleedwood | Co-op folk horror for Windows",
     "Bleedwood is a first-person survival horror game for one to four players. November 1986, one warm house and one bad road. Out now for Windows, name your own price.",
     f"""<section class="open"><img src="../{G}bleedwood-door.webp" alt="A lit doorway stands on a wet forest road, with an antlered figure in front of it" fetchpriority="high"><div><h1><img class="logo" src="../{G}bleedwood-logo.webp" alt="Bleedwood" width="1000" height="208"></h1>
<p>Four cursed locals, one warm house, one bad road. Co-op folk horror for one to four players.</p>
<div class="acts"><a class="go" href="{ITCH}bleedwood">Get it on itch.io</a><a class="more" href="{DISCORD}">Find a group on Discord</a></div><p class="small-print">Out now for Windows. Name your own price, or pay nothing. For adults: blood, gore, sudden loud noise and flashing lightning.</p></div></section>
<section class="pad" id="watch"><h2>Watch</h2>
<div class="films" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">{film("../", "bleedwood-trailer", "bleedwood-trailer", "The trailer", "2:30")}{film("../", "the-making-of-bleedwood", "making-of-bleedwood", "How it was made", "3:52", "the-making-of-bleedwood")}</div><p class="small-print">The making-of counts the hours, the tools and what went wrong.</p></section>
<section class="pad two"><div><h2>November 1986</h2><p class="lede">Four locals went out one night in Blackbough County and came back as something else: a troll, a redcap, a night-alf, and an old thing from the forest that hardly remembers having a name. They share a house grown into a dead tree. As long as the hearth burns, whatever is outside stays outside.</p></div>
<div><h2>The fire is running low</h2><p class="lede">Somebody has to go down the road for more. Search the valley for what the fire needs and try to be home before the way back closes. Three very large things live out there. One hates light. One listens. One waits above you.</p></div></section>
<section class="pad"><h2>What a night is like</h2><ul class="hands" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr))">
<li><img src="../{G}bleedwood-house.webp" alt="A house grown into the roots of a huge dead tree, lanterns lit, in the rain" loading="lazy"><h3>The house</h3><p>The one warm place in the valley. Plan at the map table, test your gun off the porch, then unbar the door.</p></li>
<li><img src="../{G}bleedwood-diner.webp" alt="A roadside diner with a red neon sign in a wet, foggy forest at night" loading="lazy"><h3>The road</h3><p>A diner, a church, a drowned tunnel and a lot of dark between them. Glass is loud, so mind where you step.</p></li>
<li><img src="../{G}bleedwood-map.webp" alt="A worn paper map held open at a crossroads, with a brass compass beside it" loading="lazy"><h3>The map</h3><p>It draws itself as you walk. The compass points the way until something big comes near, and then the needle goes mad.</p></li>
<li><img src="../{G}bleedwood-walkers.webp" alt="A shotgun fires at hooded figures on a forest road, lantern in the other hand" loading="lazy"><h3>The shotgun</h3><p>It is old. It fouls and it jams, and clearing it takes both hands and a few seconds you may not have.</p></li>
<li><img src="../{G}bleedwood-bell-ringer.webp" alt="The Bell-Ringer stands before a ruined church, seen over a lantern and a shotgun" loading="lazy"><h3>The lantern</h3><p>It runs on your arm. Crank it or lose it. The cranking makes noise, and the light can be seen from a long way off.</p></li>
<li><img src="../{G}bleedwood-chess.webp" alt="A carved chess set by candlelight, one dark piece already moved" loading="lazy"><h3>The empty chair</h3><p>There is a chessboard by the fire with nobody on the other side. You can play. Someone will.</p></li>
</ul></section>
<section class="pad two"><div><h2>Alone or together</h2><p class="lede">Play with up to three friends online with a room code, or go alone and the game plays the missing three. They carry, shoot, heal and get frightened. Each of the four has a job nobody else can do: the troll breaks things, the redcap stops a charge with a chain, the night-alf draws a circle small creatures won't cross, and the old one's lantern burns what bullets only annoy.</p></div>
<ul class="facts"><li>One to four players, online or with computer companions</li><li>One-Hand Mode for a mouse or half a gamepad</li><li>Keyboard and mouse, or gamepad</li><li>Lightning can be softened in the settings</li><li>Installer or plain zip, about 1 GB on disk</li></ul></section>
<section class="pad two"><div><h2>What you need</h2><p class="lede">Windows 10 or 11, 64-bit, and a graphics card that runs DirectX 12. On our i7-6700 with an RTX 3060 Ti it runs at about 60 frames a second at 1920x1080 and drops to the high 40s in the worst storms. We haven't been able to try slower PCs yet. A Linux and Steam Deck build is planned.</p></div>
<div><h2>Made with AI tools</h2><p class="lede">A very small studio made Bleedwood with a lot of help from generative AI, for code, writing, 3D models, textures, sound, music and voices. The <a href="{ITCH}bleedwood">store page</a> names the tools. Nothing is generated while you play.</p></div></section>""",
     G + "bleedwood-share.jpg", cls="page-bleed", up="../",
     preload="<style>@media(min-width:900px){.page-bleed .open>img{transform:translateX(15%) scale(1.32)}}@media(max-width:899px){.page-bleed .open>img{height:66%;object-position:52% 50%}.page-bleed .open::after{background:linear-gradient(transparent 34%,var(--ground) 62%)}}</style>\n",
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Bleedwood", "url": SITE + "bleedwood/", "image": SITE + G + "bleedwood-share.jpg", "description": "First-person co-op survival horror for one to four players.", "genre": ["Horror", "Survival"], "gamePlatform": "Windows", "datePublished": "2026-12-31", "sameAs": ITCH + "bleedwood", "author": {"@type": "Organization", "name": "Blind Dragon Studios", "url": SITE}})

# ------------------------------------------------------------------ Hell or Low Water, in development. Every picture but the labeled painting is from the game
page("hell-or-low-water/", "Hell or Low Water | Open-world crime game, in development",
     "Hell or Low Water is a single-player open-world crime game for Windows, in development at Blind Dragon Studios. The lake is draining, and everyone who ever sank something in it wants it back first.",
     f"""<section class="open"><img src="../{G}hell-or-low-water-night.webp" alt="The Spillway Diner and the main street of Plenty at night under sodium street lamps" fetchpriority="high"><div><h1><img class="logo" style="width:min(380px,66vw)" src="../{G}hell-or-low-water-logo.webp" alt="Hell or Low Water" width="900" height="765"></h1>
<p>The lake is draining, and everyone who ever sank something in it wants it back first.</p>
<div class="acts"><a class="go" href="{DISCORD}">Follow it on Discord</a><a class="more" href="{ITCH}">Follow us on itch.io</a></div><p class="small-print">An open-world crime game for Windows, in development. No release date yet. Picture taken in the game.</p></div></section>
<section class="pad two"><div><h2>Eleven years is a long time to hold your breath</h2><p class="lede">Eleven years ago, Tess Navarro helped sink a stolen armored truck in Lake Plenty. She was 25 and the only one caught, and she never gave the others up. Now she's out, the lake is dropping, and the truck is going to show.</p></div>
<figure><img class="wide" src="../{G}hell-or-low-water-concept.webp" alt="Painting of a woman in a denim jacket on a dry lakebed, looking past a half-buried armored truck to a ruined church" loading="lazy"><figcaption class="small-print">Concept art, made with an image model. Not a picture of the game.</figcaption></figure></section>
<section class="pad"><h2>Plenty, California</h2><p class="lede" style="margin-bottom:30px">A small town on the eastern side of the Sierra. These three are from the game as it runs today, and all of it is still being worked on.</p><ul class="hands">
<li><img src="../{G}hell-or-low-water-street.webp" alt="The main street of Plenty in low golden sun" loading="lazy"><h3>The town</h3><p>One main street, a clinic, a diner, and people who remember what you did.</p></li>
<li><img src="../{G}hell-or-low-water-lakebed.webp" alt="Brick ruins and a stranded boat on a pale dry lakebed, mountains behind" loading="lazy"><h3>The lakebed</h3><p>Old Plenty went under when the lake was filled. As the water drops, it comes back a street at a time.</p></li>
<li><img src="../{G}hell-or-low-water-pass.webp" alt="A snowy mountain road with a guard rail, high above a forested valley" loading="lazy"><h3>The mountain</h3><p>The pass road climbs until it turns white. Snow stays up there, and so do some people.</p></li>
</ul></section>
<section class="pad two"><div><h2>Where it stands</h2><p class="lede">An early version runs. You can walk, drive, swim, climb, ride a zipline, steal a car and get chased for it, and there is a helicopter you can crash. The cars, the guns and the animation still need a lot of work, and the story missions come after that.</p></div>
<ul class="facts"><li>Single-player, in first or third person</li><li>A main story of four to six hours is planned, in two parts</li><li>The water level and the season change as the story moves</li><li>Made in Godot 4.8 for Windows</li><li>Made with the help of AI tools</li></ul></section>""",
     G + "hell-or-low-water-share.jpg", cls="page-lake", up="../",
     preload="<style>.page-lake figure{margin:0}</style>\n",
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Hell or Low Water", "url": SITE + "hell-or-low-water/", "image": SITE + G + "hell-or-low-water-share.jpg", "description": "A single-player open-world crime game for Windows, in development.", "genre": ["Action", "Adventure"], "gamePlatform": "Windows", "author": {"@type": "Organization", "name": "Blind Dragon Studios", "url": SITE}})

# ------------------------------------------------------------------ Vaultsworn
page("vaultsworn/", "Vaultsworn | One-handed demon-slaying action for Windows", "Nine seals, one blade. Vaultsworn is an action game for Windows that you can play with a single hand.",
     f"""<section class="open"><img src="../{G}vaultsworn-hero.webp" alt="The Slayer before the burning Vault gate" fetchpriority="high"><div><h1>Vaultsworn</h1><p>For a hundred winters the Vault held. Now it is open, and it is your name on the oath.</p>
<div class="acts"><a class="go" href="https://github.com/Blind-Dragon-Studios/Vaultsworn/releases/latest">Download for Windows</a><a class="more" href="{ITCH}vaultsworn">Find it on itch.io</a></div></div></section>
<section class="pad two"><div><h2>Nine shrines, any order</h2><p class="lede">Cross the Vale and restore the shrines as you please. The storm spreads with every one, because the Vault fights back. Then return to the gate, where the Demon Lord has been waiting for somebody worth the trouble.</p></div><img class="wide" src="../{G}vaultsworn-wheat.webp" alt="The Slayer in a field of golden wheat under a red sky" loading="lazy"></section>
<section class="pad two"><img class="wide" src="../{G}vaultsworn-riposte.webp" alt="A riposte landing on a demon" loading="lazy"><div><h2>One hand is enough</h2><p class="lede">The whole game fits under one hand. Deflect, answer with a riposte, and let the Wrath build until you need it.</p><ul class="facts"><li>Four lands and eight kinds of demon</li><li>21 boons to shape a run</li><li>Story, Normal and Nightmare</li><li>Built in Unity 6, with the <a href="https://github.com/Blind-Dragon-Studios/Vaultsworn">source on GitHub</a></li></ul></div></section>""",
     G + "vaultsworn-hero.webp", cls="vault page-vault", up="../",
     ld={"@context": "https://schema.org", "@type": "VideoGame", "name": "Vaultsworn", "url": SITE + "vaultsworn/", "image": SITE + G + "vaultsworn-hero.webp", "genre": "Action", "gamePlatform": "Windows", "author": {"@type": "Organization", "name": "Blind Dragon Studios", "url": SITE}})

# ------------------------------------------------------------------ the smaller ones
for i, g in enumerate(GAMES):
    more_games = [GAMES[(i + k) % len(GAMES)] for k in range(1, 5)]
    more = f'<a class="more" href="{g["more"][1]}">{g["more"][0]}</a>' if "more" in g else ""
    pic = f'<img class="wide" src="../../{g["img2"]}" alt="" loading="lazy">' if "img2" in g else ""
    page(f'games/{g["id"]}/', f'{g["name"]} | Blind Dragon Studios', f'{g["line"]} {g["kind"]}.',
         f"""<section class="open"><img src="../../{g["img"]}" alt="{g["name"]}" fetchpriority="high"><div><h1>{g["name"]}</h1><p>{g["line"]}</p>
<div class="acts"><a class="go" href="{g["go"][1]}">{g["go"][0]}</a>{more}</div></div></section>
<section class="pad two"><div><p class="lede">{g["text"]}</p><ul class="facts" style="margin-top:28px">{"".join(f"<li>{f}</li>" for f in g["facts"])}</ul></div>{pic}</section>
<section class="pad"><h2>More games</h2>{cards(more_games, "../../")}</section>""",
         g["img"], cls="small", up="../../", flood=g["flood"],
         ld={"@context": "https://schema.org", "@type": "VideoGame", "name": g["name"], "url": f'{SITE}games/{g["id"]}/', "image": SITE + g["img"], "description": g["text"], "author": {"@type": "Organization", "name": "Blind Dragon Studios", "url": SITE}})

# ------------------------------------------------------------------ sitemap
urls = ["", "ash-bell/", "bleedwood/", "hell-or-low-water/", "vaultsworn/", "island-mystery/", "play.html", "games/cerebrum/"] + [f'games/{g["id"]}/' for g in GAMES]
NEW = {u: "2027-01-02" for u in ("", "bleedwood/", "hell-or-low-water/")}
(ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{NEW.get(u, '2026-12-27')}</lastmod></url>\n" for u in urls) + "</urlset>\n", encoding="utf8", newline="\n")
