"""English pages, part 1: navigation, form, home and pool types. Part 2 in content_en2.py. Keys match content_el*.py."""

NAV = [("prokat", "Prefab pools"), ("liner", "Liner"), ("stages", "Build"), ("projects", "Projects"),
       ("areas", "Areas"), ("faq", "Questions")]

MENU = [
    ("Pool types", [("prokat", "What a prefab pool is"), ("skimmer", "Skimmer pool"), ("overflow", "Overflow pool"),
                    ("mini", "Small pool"), ("raised", "Raised pool"), ("slope", "Pool on a slope"), ("rentals", "Pool for holiday rentals")]),
    ("Build & equipment", [("stages", "Build stages"), ("panels", "Galvanised panels"), ("liner", "Pool liner"),
                           ("colours", "Liner colours"), ("steps", "Steps & ladders"), ("filter", "Filtration"),
                           ("salt", "Salt chlorination"), ("light", "Lighting"), ("heat", "Heating"),
                           ("cover", "Pool cover"), ("deck", "Deck & surround")]),
    ("Planning", [("size", "Pool size"), ("permit", "Permit"), ("time", "How long it takes"),
                  ("cost", "What sets the price"), ("safety", "Safety"), ("maint", "Maintenance"),
                  ("winter", "The pool in winter"), ("reline", "Liner replacement")]),
    ("Pisina-Prokat", [("projects", "Projects"), ("areas", "Areas"), ("faq", "Questions"), ("contact", "Contact")]),
]

FORM = dict(eb="Free, no-obligation quote", h="Let's see which pool fits your plot",
            p="Tell us the area and a rough size. The technician calls you back, usually the same day, and the price is worked out for your pool.",
            l1="Monday–Saturday", name="Name", phone="Phone", area="Area or island", type="You are looking for",
            opts=["Skimmer pool", "Overflow pool", "Small or raised pool", "New liner for an existing pool", "Not decided yet"],
            dims="Rough size", msg="Comments", send="Send request", alt="or send the same by:",
            note="We use your details only to reply to you.", privt="Privacy")


def _home(p, B):
    L = lambda k: B.path_of("en", k)  # noqa: E731
    tiles = [("skimmer", "pisina-prokat-xylini-stefani-gazon", "Skimmer", "The classic pool for gardens and holiday homes."),
             ("overflow", "pisina-yperxeilisis-anthraki-liner", "Overflow", "Water level with the paving, a mirror finish."),
             ("mini", "mikri-pisina-prokat-skalia-thea", "Small", "For courtyards and small plots."),
             ("raised", "yperypsomeni-pisina-kanapes-kipos", "Raised", "Above ground, with less digging.")]
    tile_html = "".join('<a class="tile" href="%s">%s<span><b>%s</b><small>%s</small></span></a>' % (
        L(k), B.pic(n, "en", "(min-width: 980px) 24vw, 50vw", zoom=False), t, s) for k, n, t, s in tiles)
    return """<section class="hero"><div class="w hero-g">
 <div class="hero-t">
  <p class="eyebrow">Prefab pools · Attica, the islands, all of Greece</p>
  <h1>Prefab pools in Greece: a steel frame, a made-to-measure liner and one team from survey to water</h1>
  <p class="lead">We have been designing and building prefab swimming pools for 28 years. Galvanised steel panels, a PVC liner cut to your pool and equipment that is set up before we leave. The price is worked out for each pool.</p>
  <div class="cta"><a class="btn" href="#forma">Ask for a quote</a><a class="btn btn-o" href="{erga}">See projects</a></div>
  <ul class="nums"><li><b>28</b>years of experience</li><li><b>10</b>year written liner warranty</li><li><b>&lt;50 m²</b>small-scale works approval</li></ul>
 </div>
 <div class="hero-m">
  <div class="hm1">{h1}</div><div class="hm2">{h2}</div><div class="hm3">{h3}</div>
 </div>
</div></section>
<section class="band"><div class="w"><div class="bh"><div><p class="eyebrow">Choose a type</p><h2>Four shapes of pool, one way of building</h2></div><a href="{prokat}">What a prefab pool is →</a></div>
<div class="tiles">{tiles}</div></div></section>
<section class="band band-ink"><div class="w two">
 <div><p class="eyebrow">Why prefab</p><h2>What holds the water is made in a factory. What makes it beautiful is made on your plot.</h2>
 <p>The walls arrive ready: galvanised steel panels that bolt together and are held by triangular braces. On site we do the digging, the pipework and the liner. That makes the build predictable and tidy, and it does not drag on for months.</p>
 <p><a class="lnk-w" href="{stages}">The build stages →</a></p></div>
 <ol class="mini-steps"><li><b>Site survey</b>We measure and check the ground, access and power.</li><li><b>Approval</b>An engineer files the paperwork for pools up to 50 m².</li><li><b>Dig & frame</b>Base, panels, pipework.</li><li><b>Liner & water</b>Welding, filling, setting up.</li></ol>
</div></section>
<section class="band"><div class="w two two-r">
 <div>{liner}</div>
 <div><p class="eyebrow">Haogenplast liner</p><h2>The liner sets the colour of the water</h2>
 <p>A white liner gives light turquoise. Sand gives the green-blue of a beach. Charcoal gives a deep blue that makes the pool look like a lake. We bring samples so you can see them in the sunlight of your own garden.</p>
 <p><a href="{colours}">Choosing a liner colour →</a> · <a href="{liner_p}">All about the liner →</a></p></div>
</div></section>
<section class="band band-soft"><div class="w"><div class="bh"><div><p class="eyebrow">Projects</p><h2>From Limnos to Corfu</h2></div><a href="{erga}">All projects →</a></div>
{gal}</div></section>
<section class="band"><div class="w"><div class="bh"><div><p class="eyebrow">Guides</p><h2>Before you decide</h2></div></div>
<ul class="guide-list">
<li><a href="{size}">What size of pool do I need?</a></li><li><a href="{permit}">Do I need a permit for a prefab pool?</a></li>
<li><a href="{time}">How many weeks until we swim?</a></li><li><a href="{cost}">What sets the price of a pool</a></li>
<li><a href="{salt}">Salt or chlorine?</a></li><li><a href="{maint}">How much work is maintenance?</a></li>
<li><a href="{rentals}">A pool for a villa or holiday let</a></li><li><a href="{winter}">What to do with the pool in winter</a></li></ul></div></section>
""".format(erga=L("projects"), prokat=L("prokat"), stages=L("stages"), colours=L("colours"), liner_p=L("liner"), size=L("size"),
           permit=L("permit"), time=L("time"), cost=L("cost"), salt=L("salt"), maint=L("maint"), rentals=L("rentals"), winter=L("winter"),
           tiles=tile_html,
           h1=B.pic("pisina-prokat-veranta-thea-thalassa", "en", "(min-width: 980px) 34vw, 100vw", eager=True),
           h2=B.pic("pisina-yperxeilisis-thea-xorio", "en", "(min-width: 980px) 17vw, 50vw"),
           h3=B.pic("galvanismena-panels-pisinas-seira", "en", "(min-width: 980px) 17vw, 50vw"),
           liner=B.fig("liner-psifida-pisina-gemisma", "en"),
           gal=B.gallery(["pisina-prokat-limnos-petrino-spiti", "pisina-anthraki-liner-skalia", "yperypsomeni-pisina-deck-nychta",
                          "pisina-prokat-deck-xaplostres-thea"], "en", "gal gal-4"))


def S(**kw):
    kw.setdefault("article", True)
    return kw


PAGES = {"home": dict(
    path="/en/", title="Prefab pools in Greece | Steel panels and liner | Pisina-Prokat",
    desc="Prefab swimming pools in Greece with galvanised steel panels and Haogenplast liner. Skimmer, overflow, small and raised pools in Attica and the islands.",
    h1="Prefab pools in Greece", short="Home", hero="pisina-prokat-veranta-thea-thalassa", body=_home, cls="home",
    faq=[("How long does a prefab pool last?", "The galvanised frame is permanent and lasts for decades. The liner has a 10-year written warranty, and when it eventually wears it is replaced without touching the frame."),
         ("What does a prefab pool cost?", "We do not publish 'from' prices. The price depends on size, circulation system, liner, equipment and access to the site, so we give it in writing, itemised, after the site survey."),
         ("Do you build on the islands?", "Yes. We have built pools on Limnos, Mykonos, Rhodes, Corfu and Salamina. The panels travel easily by lorry and ferry.")],
    faq_title="Three questions we hear every day")}

PAGES["prokat"] = S(
    slug="prefab-pools", short="Prefab pools", kicker="Pool types",
    title="Prefab swimming pools: what they are, how they are built",
    desc="What a prefab pool is: galvanised steel panels, reinforced PVC liner and pipework. How it is put together, how long it lasts and which types exist.",
    h1="Prefab pools: a permanent pool made from ready parts",
    lead="The word 'prefab' confuses people. It is not inflatable and it is not a pool for one summer. It is a permanent pool whose walls are made in a factory and assembled on site.",
    hero="galvanismena-panels-pisinas-seira",
    facts=[("2 mm", "steel panels"), ("1.5 mm", "liner thickness"), ("10 years", "liner warranty")],
    secs=[
        ("What it is made of", """<p>Every prefab pool we build has four main parts:</p>
<ul class="ticks"><li><b>Frame</b> of galvanised steel panels, bolted together to form the walls.</li>
<li><b>Braces</b>: steel triangles behind each joint that keep the walls vertical once the pool is full.</li>
<li><b>Liner</b>: a watertight PVC membrane covering floor, walls and steps. This is what you see and touch.</li>
<li><b>Plumbing and plant room</b>: jets, skimmer or overflow channel, pipes, pump and filter.</li></ul>
<p>More on each part: {{k:panels|galvanised panels}} and {{k:liner|pool liner}}.</p>"""),
        ("Why choose prefab", """<p>The main advantage is <b>predictability</b>. The parts have known sizes and strengths, so we know from day one how the pool will behave, and the schedule holds.</p>
<p>The pool is also <b>repairable</b>. If, years later, you want another colour or the liner is tired, only the membrane is changed. The frame stays.</p>
<p>And it <b>travels</b>. Panels stack on a lorry, go on a ferry and reach islands and villages where building on site would be hard.</p>
{{ph:trigona-antistirixis-panels-pisinas}}"""),
        ("Which types exist", """<p>The same frame makes different pools. What changes is how the water returns to the filter and where the surface sits:</p>
<ul><li>{{k:skimmer|Skimmer pool}}: water a few centimetres below the coping.</li>
<li>{{k:overflow|Overflow pool}}: water level with the paving.</li>
<li>{{k:mini|Small pool}} for courtyards and {{k:raised|raised pool}} above ground.</li>
<li>{{k:slope|Pool on a slope}}, where the ground falls away.</li></ul>"""),
        ("How long it lasts", """<p>The galvanised steel never touches the water, the liner protects it. The frame lasts as long as the house. The liner has a 10-year warranty and, with balanced water, usually lasts longer. See when and how a {{k:reline|liner replacement}} is done.</p>"""),
    ],
    faq=[("Is a prefab pool temporary?", "No. It is set into the ground or clad, has permanent pipework and a plant room, and stays in place for decades."),
         ("Can it be any shape?", "Panels make straight-sided shapes: rectangles, L-shapes, recesses for steps. The liner is cut exactly to the shape.")],
    rel=["stages", "panels", "liner", "skimmer"])

PAGES["skimmer"] = S(
    slug="skimmer-pool", short="Skimmer pool", kicker="Pool type",
    title="Skimmer pool: the classic prefab pool for a home",
    desc="How a prefab skimmer pool works, where it suits, how many skimmers it needs and how they are fitted into the galvanised steel panels.",
    h1="Skimmer pool: simple, economical to run, well proven",
    lead="In a skimmer pool the water surface sits a little below the coping. Openings in the wall, the skimmers, skim the surface and send the water to the filter.",
    hero="pisina-prokat-xylini-stefani-gazon",
    facts=[("15–20 cm", "water below coping"), ("1 skimmer", "per ~25 m² of surface")],
    secs=[
        ("How it works", """<p>The pump draws water from the skimmers and the main drain, pushes it through the filter and returns it through the jets. Jets face the skimmers so the surface drifts towards them, carrying leaves, dust and sun cream.</p>
<p>Each skimmer has a basket for larger debris and a weir flap. You empty the basket by hand, usually once a week.</p>
{{ph:skimmer-se-galvanismeno-panel}}"""),
        ("Where it suits", """<p>Gardens, holiday homes and family houses where you want a pool that asks little of you. It needs no balance tank, so the plant room is smaller and the first fill uses less water.</p>
<p>It also suits windy spots: the lower water level keeps ripples inside the pool.</p>"""),
        ("How many skimmers, and where", """<p>A practical rule is one skimmer for about every 25 m² of water surface, always on the side the prevailing wind blows towards. An 8 × 4 m pool gets two. The skimmer bolts onto a panel before the liner goes in, and the liner is cut around it with a sealing flange.</p>"""),
        ("Coping and surround", """<p>Because the water sits lower, the coping shows. It can be marble, stone, tile or timber. More in {{k:deck|deck and surround}}.</p>{{ph:xylini-stefani-pisinas-konta}}"""),
    ],
    faq=[("Is a skimmer pool worse than an overflow pool?", "No, just different. It cleans the surface a little less evenly, but it is simpler and cheaper to run."),
         ("Can I convert it to overflow later?", "In practice no, because the walls, channel and plant room all change. That is why we decide at the start.")],
    gal=["pisina-skimmer-mple-liner-gemisma", "skala-inox-pisina-prokat", "pisina-prokat-limnos-petrino-spiti"],
    rel=["overflow", "filter", "deck", "size"])

PAGES["overflow"] = S(
    slug="overflow-pool", short="Overflow pool", kicker="Pool type",
    title="Prefab overflow pool: channel, balance tank, mirror finish",
    desc="An overflow pool with a galvanised frame and liner: how the grated channel works, what the balance tank does and when an overflow pool is worth it.",
    h1="Overflow pool: water right up to the paving",
    lead="In an overflow pool the water level is the same as the paving around it. Water spills continuously into a grated channel and from there goes to the filter.",
    hero="pisina-yperxeilisis-anthraki-liner",
    facts=[("0 cm", "between water and paving"), ("1", "balance tank")],
    secs=[
        ("What the channel does", """<p>Around the pool, or along one or two sides, runs a channel covered by a grating. Water flows over the edge, drops into the channel and runs down to a tank. From the tank the pump sends it through the filter and back into the pool through floor jets.</p>
<p>The whole surface is skimmed evenly and the water looks like stretched fabric.</p>
{{ph:skeletos-kanaliou-yperxeilisis-pisina}}"""),
        ("The balance tank", """<p>When people get in, the level rises and more water spills into the channel. That water needs somewhere to go: the balance tank. We size it from the pool surface and the number of bathers. A float valve tops it up automatically when the level drops.</p>"""),
        ("Where it is worth it", """<p>Villas with a view, holiday lets and gardens where the pool is the centrepiece. The surface becomes a mirror for sky and landscape, and the photos for {{k:rentals|holiday lets}} look different.</p>
<p>Overflow needs a larger plant room, a slightly bigger pump and precise levelling. With panels, the overflow edge is adjusted to the millimetre before the liner goes in.</p>
{{ph:schara-yperxeilisis-pisina-prokat}}"""),
        ("Liner for overflow", """<p>Dark liners (charcoal, dark grey) give the strongest mirror effect. Light ones give bright, tropical water. See {{k:colours|liner colours}}.</p>"""),
    ],
    faq=[("Does an overflow pool lose water?", "No more than any pool. Water that spills over returns from the tank. There is always evaporation, slightly more because of movement at the edge."),
         ("Is it noisy?", "A soft trickle in the channel. With the level and grating set correctly you hear it only standing next to it.")],
    gal=["pisina-yperxeilisis-thea-xorio", "pisina-yperxeilisis-anthraki-liner"],
    rel=["skimmer", "rentals", "colours", "filter"])

PAGES["mini"] = S(
    slug="small-pool", short="Small pool", kicker="Pool type",
    title="Small prefab pool for a courtyard or small plot",
    desc="A small prefab pool: which sizes make sense, how it fits in a courtyard, steps that double as seating and a plant room that stays out of sight.",
    h1="Small pool: plenty of water in a few square metres",
    lead="You do not need a big plot for a pool. A small prefab pool, from 3 × 2 m upwards, is enough for cooling off, play and relaxing, and it needs less upkeep.",
    hero="mikri-pisina-prokat-skalia-thea",
    facts=[("3 × 2 m", "from"), ("1.10 m", "usual depth"), ("less", "water & power")],
    secs=[
        ("Which size makes sense", """<p>For two to four people to sit comfortably, allow about 2 m² per person. A 4 × 2.5 m pool is already comfortable for a family. If you also want to swim, look at length: under 5 m you get two or three strokes. More on {{k:size|pool size}}.</p>"""),
        ("Steps that become seating", """<p>In a small pool the steps are more than a way in. We make them wide, full-width or in a corner, so you can sit in the water. The liner covers the steps too, so the whole interior has the same colour and finish.</p>
{{ph:skalia-gonias-pisina-prokat}}"""),
        ("Where the plant room goes", """<p>In small gardens the plant room can be a small pit under the deck or a box against a wall. A small pump and sand filter fit in less than a square metre. The closer to the pool, the smaller the losses.</p>"""),
        ("Small and warm", """<p>Less water warms up faster. With a cover and a small heat pump, a small pool opens earlier in spring and closes later in autumn. See {{k:heat|pool heating}} and {{k:cover|pool cover}}.</p>"""),
    ],
    faq=[("Does a small pool need a permit?", "Pools up to 50 m² usually need a small-scale works approval, as explained on the permit page."),
         ("Can it be a spa with hydromassage?", "Yes. We add massage jets and a separate pump, as in our project on Limnos.")],
    gal=["spa-pisina-prokat-limnos-veranta", "skalia-pisinas-liner-leuko"],
    rel=["raised", "size", "permit", "heat"])

PAGES["raised"] = S(
    slug="raised-pool", short="Raised pool", kicker="Pool type",
    title="Raised prefab pool: above ground, clad and finished",
    desc="A raised prefab pool with a galvanised frame, clad in decking, stone or render. Less excavation, a built-in bench, a solution for rocky ground.",
    h1="Raised pool: when the ground does not want digging",
    lead="A raised pool stands fully or partly above ground. The same steel frame, clad on the outside, becomes a wall that can double as a bench.",
    hero="yperypsomeni-pisina-kanapes-kipos",
    facts=[("0–100%", "above ground"), ("less", "spoil from digging")],
    secs=[
        ("When we choose it", """<p>When there is rock underneath, when excavation is hard because of access, or when you want the pool level with the terrace. Also when you like sitting on the edge with your feet in the water, as on a bench.</p>
{{ph:skeletos-yperypsomenis-pisinas-solines}}"""),
        ("How it is clad", """<p>The panels are made watertight by the liner, but outside they need a finish. The most common options are:</p>
<ul class="ticks"><li><b>Decking</b> in timber or composite, laid horizontally.</li><li><b>Stone or tile</b> on a frame.</li><li><b>White render</b> on cement board, for a Cycladic look.</li></ul>
<p>On top goes a coping wide enough to sit on. Add cushions and a plant and the pool becomes a seating area.</p>"""),
        ("Pipework and safety", """<p>Pipes run behind the cladding and stay accessible for repairs. The wall height alone makes it harder for small children to get in, but it never replaces supervision. See {{k:safety|pool safety}}.</p>"""),
        ("At night", """<p>LED lights in the pool and a hidden strip under the coping make a raised pool look as if it floats. More on {{k:light|pool lighting}}.</p>{{ph:yperypsomeni-pisina-deck-nychta}}"""),
    ],
    faq=[("Is it cheaper than an in-ground pool?", "It depends. You save on digging but pay for the cladding. We price both options for the same plot so you can compare."),
         ("Can it be half in the ground?", "Yes, and that is often the best solution, for example 60 cm sunk and 50 cm above ground.")],
    rel=["mini", "slope", "deck", "light"])

PAGES["slope"] = S(
    slug="pool-on-a-slope", short="Pool on a slope", kicker="Special case",
    title="Pool on a sloping plot: prefab pool solutions",
    desc="How a prefab pool is built on a sloping plot: half sunk, half raised, retaining, an overflow edge towards the view and access for machinery.",
    h1="Pool on a slope: turning the gradient into an advantage",
    lead="Many plots on the islands and in the suburbs fall away. The slope looks like an obstacle, but it often gives the view that makes a pool stand out.",
    hero="pisina-yperxeilisis-thea-xorio",
    facts=[("dig", "on the high side"), ("clad", "on the low side")],
    secs=[
        ("The basic idea", """<p>On sloping ground the pool sits half in, half out. On the high side we dig. On the low side the frame stays above ground and is clad, like a {{k:raised|raised pool}}. Less spoil leaves the site and less retaining is needed.</p>"""),
        ("Overflow towards the view", """<p>If the low side faces the sea or a valley, an overflow edge fits there: water spills towards the view and the pool seems to continue into the horizon. The channel sits lower, out of sight from the terrace. See {{k:overflow|overflow pool}}.</p>{{ph:pisina-prokat-veranta-thea-thalassa}}"""),
        ("What we check on the survey", """<ul class="ticks"><li>The type of ground: soil, rock, old fill.</li><li>How much the level changes along the pool.</li><li>Where rainwater goes, so it does not collect behind the walls.</li><li>How the digger gets in and where the spoil goes.</li></ul>
<p>On steep plots we work with your engineer on retaining walls around the pool.</p>"""),
        ("Plant room on the low side", """<p>The slope helps: the plant room goes at the low point, inside the cladding, and the pump works with flooded suction, without lifting water uphill.</p>"""),
    ],
    faq=[("Can a pool go on a rocky hillside?", "Yes. We dig as far as the rock reasonably allows and raise the rest of the pool above ground.")],
    rel=["raised", "overflow", "areas_kyklades", "stages"])

PAGES["rentals"] = S(
    slug="pool-for-holiday-rentals", short="Pool for holiday rentals", kicker="For hosts",
    title="Pool for an Airbnb, villa or holiday let in Greece",
    desc="A prefab pool for a villa, Airbnb or holiday let: built off-season, sized for many bathers, with the rules, safety and photos that bring bookings.",
    h1="A pool for holiday lets: ready before May",
    lead="For a holiday let, the pool is often the reason for the booking. A prefab pool is built in winter, in a few weeks, and is ready when the season opens.",
    hero="pisina-prokat-deck-xaplostres-thea",
    facts=[("winter", "the best time to build"), ("2×", "turnover through the filter a day")],
    secs=[
        ("When to start", """<p>Count back from the first booking. You need time for the {{k:permit|approval}}, for the build and a week or two for the water to settle. A request in October or November is ideal for a pool ready in April. On the islands, allow for ferry schedules too.</p>"""),
        ("Equipment for many bathers", """<p>In a holiday let the pool works harder than at home: more people, more sun cream, bathers all day. We recommend:</p>
<ul class="ticks"><li>Filter and pump with headroom, so all the water passes through the filter several times a day.</li><li>{{k:salt|Salt chlorination}} with automatic pH control, for steady disinfection without daily chlorine.</li><li>A variable-speed pump for an electricity bill that does not scare you.</li></ul>"""),
        ("Photos that sell", """<p>Guests choose from photos. An {{k:overflow|overflow edge}}, a dark liner and LED lights give images that stand out on the platforms. Ask to see our work in the {{k:areas_kyklades|Cyclades}} and the {{k:areas_dodekanisa|Dodecanese}}.</p>{{ph:pisina-liner-psifida-deck-fotismos}}"""),
        ("Rules and safety", """<p>Pools at tourist accommodation have extra requirements depending on the category and the operating licence. Your engineer knows what applies. On our side we use anti-slip liner on the steps, clear depth markings and safe suction covers.</p>"""),
    ],
    faq=[("Can you look after the pool during the season?", "In Attica, yes. On the islands we train the person running the property and stay available by phone and WhatsApp.")],
    rel=["overflow", "salt", "permit", "time"])

from content_en2 import more  # noqa: E402
PAGES.update(more())
