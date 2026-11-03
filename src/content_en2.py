"""English pages, part 2: build, equipment and planning guides. Part 3 in content_en3.py."""


def S(**kw):
    kw.setdefault("article", True)
    return kw


def more():
    P = {}
    P["stages"] = S(
        slug="build-stages", short="Build stages", kicker="Build",
        title="Building a prefab pool: 8 stages from survey to water",
        desc="The stages of building a prefab pool: site survey, approval, setting out, excavation, base, panels, pipework, liner, filling and handover.",
        h1="How a prefab pool is built, step by step",
        lead="The order of work is always the same, whatever the size of the pool. That is the advantage of prefab: from day one you know what comes next.",
        hero="panels-pisinas-mesa-stin-ekskafi",
        facts=[("8", "stages"), ("1", "team throughout")],
        secs=[
            ("1. Site survey", """<p>We visit, measure, look at the ground, at access for a lorry and digger, and at where power and water are. We talk about how you will use the pool. Then we send a written proposal with a drawing and a price.</p>"""),
            ("2. Approval", """<p>The engineer files the {{k:permit|small-scale works approval}} or the permit required. While we wait, we order panels, liner and equipment.</p>"""),
            ("3. Setting out and excavation", """<p>We mark the outline on the ground, leaving room all round for braces and pipework. The digger opens the hole to the depth on the drawing. The spoil is either taken away or kept for backfill.</p>"""),
            ("4. Base", """<p>At the bottom we make a firm, level base. The panels stand on it and the liner will rest on it, so it must be smooth and free of stones.</p>{{ph:vasi-dapedo-pisinas-prokat}}"""),
            ("5. Panels and braces", """<p>The {{k:panels|galvanised panels}} are bolted side by side, with a triangular brace at every joint. We adjust plumb and level, because that decides how straight the waterline will look.</p>"""),
            ("6. Pipework and plant room", """<p>We cut openings for skimmers, jets, lights and the main drain and run pipes to the plant room. Everything is pressure-tested before anything is closed up.</p>"""),
            ("7. Liner", """<p>The {{k:liner|liner}} is laid out, heat-welded at the seams and fixed around the top. Then we cut the openings and fit the flanges.</p>{{ph:topothetisi-gkri-liner-pisina-prokat}}"""),
            ("8. Filling, backfill, handover", """<p>We fill the pool and backfill outside the walls at the same time, so the pressures balance. We start the pump and filter, set the water chemistry and show you what to do. Coping and {{k:deck|decking}} follow.</p>"""),
        ],
        faq=[("How long does all this take?", "Work on site usually takes a few weeks. The full timeline is on the page 'How long it takes'."),
             ("Do I need to be there?", "We need you at the survey and the handover. In between we send you photos.")],
        gal=["panels-pisinas-mesa-stin-ekskafi", "pisina-prokat-prin-to-nero", "gemisma-nerou-liner-ammou-pisina"],
        rel=["time", "permit", "panels", "liner"])

    P["panels"] = S(
        slug="steel-wall-panels", short="Galvanised panels", kicker="Build",
        title="Galvanised steel pool panels: the frame of a prefab pool",
        desc="What the galvanised steel panels of a prefab pool are, how thick the steel is, how they bolt together and are braced, and why they do not rust.",
        h1="Galvanised panels: the walls that hold the water",
        lead="The panels are ribbed steel sheets, hot-dip galvanised. They bolt together, take triangular braces and become the walls of the pool.",
        hero="trigona-antistirixis-panels-pisinas",
        facts=[("2 mm", "steel"), ("1.10 / 1.50 m", "panel heights"), ("hot-dip", "galvanising")],
        secs=[
            ("Material and galvanising", """<p>Each panel is a 2 mm steel sheet formed with ribs so it takes the water pressure without bending. Galvanising is done by dipping in molten zinc, which bonds with the steel and protects it from corrosion.</p>
<p>Inside, the panel touches the liner; outside, the backfill. Water never reaches it.</p>"""),
            ("Heights and sizes", """<p>Panels come in two main heights, 1.10 m and 1.50 m, which set the depth at the walls. For deeper areas the floor slopes down towards the middle. The panel widths allow almost any rectangular size, in steps of a few tens of centimetres.</p>{{ph:galvanismena-panels-pisinas-seira}}"""),
            ("Braces", """<p>Behind every joint goes a triangular brace fixed to the base. The braces have an adjuster that brings the wall exactly vertical. Once the pool is full and backfilled, the system locks in place.</p>"""),
            ("Openings for equipment", """<p>Skimmers, jets, lights and overflow gratings fix to the panels in ready-made or site-cut openings. Because their positions come from the drawing, we know in advance where every pipe will run.</p>{{ph:skimmer-se-galvanismeno-panel}}"""),
        ],
        faq=[("Do the panels rust over the years?", "The zinc protects the steel even where it gets scratched. And since the liner keeps the water away, the panels live in a dry environment.")],
        gal=["panels-pisinas-mesa-stin-ekskafi", "skalia-gonias-pisina-prokat"],
        rel=["stages", "liner", "prokat", "slope"])

    P["liner"] = S(
        slug="pool-liner", short="Pool liner", kicker="Materials",
        title="Pool liner: thickness, warranty and how long it lasts",
        desc="Haogenplast pool liner: 1.5 mm reinforced PVC membrane, heat-welded on site, anti-slip ranges, a 10-year written warranty and how to look after it.",
        h1="Pool liner: the watertight surface you see and touch",
        lead="The liner is a reinforced PVC membrane covering the whole inside of the pool. It makes the pool watertight, it gives the water its colour and it is what you touch when you swim.",
        hero="topothetisi-gkri-liner-pisina-prokat",
        facts=[("1.5 mm", "thickness"), ("10 years", "written warranty"), ("Haogenplast", "manufacturer")],
        secs=[
            ("What it is made of", """<p>Two layers of PVC with polyester mesh between them. The mesh gives tear strength and keeps the dimensions stable in the heat. The top layer has a lacquer that protects against sun and pool chemicals.</p>"""),
            ("How it is fitted", """<p>The liner arrives in rolls. On site it is laid out and cut to the pool, and the strips are joined by heat welding: hot air melts both surfaces into one. Seams get a bead of liquid PVC for extra sealing. At the top the liner is fixed into a special profile.</p>{{ph:skalia-pisinas-liner-leuko}}"""),
            ("Anti-slip liner", """<p>For steps and shallow areas there are textured ranges, such as Haogenplast 3D. Your foot grips without the surface feeling rough. For pools with children or at holiday lets we recommend it at least on the steps.</p>"""),
            ("How long it lasts and what wears it", """<p>The warranty is 10 years. Liners that last longest have one thing in common: stable water chemistry. High chlorine and low pH eat the lacquer. See {{k:salt|salt chlorination}} and {{k:maint|maintenance}}. When the time comes, a {{k:reline|liner replacement}} is done without touching the frame.</p>"""),
        ],
        faq=[("Does the liner tear easily?", "Not in normal use. A sharp object can puncture it, but small holes are patched with the same material, even underwater."),
             ("Does it fade in the sun?", "The lacquer protects against UV. Over the years the colour softens slightly, mostly around the waterline.")],
        rel=["colours", "reline", "steps", "stages"])

    P["colours"] = S(
        slug="liner-colours", short="Liner colours", kicker="Materials",
        title="Pool liner colours: how they change the colour of the water",
        desc="White, blue, sand, grey or charcoal liner? The water colour each one gives, the Haogenplast ranges available and how we choose with real samples.",
        h1="Liner colours: you choose the colour of the water",
        lead="Water has no colour of its own. It takes the colour of the liner, the sky and the depth. That makes the liner the most visible decision about your pool.",
        hero="tirkouaz-nero-leuko-liner",
        facts=[("8+", "Haogenplast ranges"), ("samples", "at your place")],
        secs=[
            ("White and light blue", """<p>They give the bright turquoise everyone links with the Cyclades. The pool looks shallower and cleaner, and every leaf on the floor shows at once, which helps with upkeep.</p>{{ph:liner-haogenplast-classic-leuko}}"""),
            ("Sand", """<p>The water turns a green-blue, like a sandy beach. It suits stone houses, timber and natural gardens, and it hides dust a little better.</p>{{ph:gemisma-nerou-liner-ammou-pisina}}"""),
            ("Grey and charcoal", """<p>The water becomes deep blue or lake green, depending on the light. With an overflow edge it gives a strong mirror effect. Dark liners absorb more sun, so the water warms a little faster.</p>{{ph:pisina-skouro-liner-xylino-deck}}"""),
            ("Patterns: mosaic, stone, marble", """<p>Beyond plain colours, the Matrix, Stoneflex, Snapir and other ranges have printed mosaic or stone patterns. Close up they look like tiling; from a distance they give the water depth.</p>"""),
            ("How we choose", """<p>Samples in hand, in the light of your own garden, next to the coping and paving you will have. Put a sample in a bowl of water for an idea of the result. Photos on a screen always mislead a little.</p>"""),
        ],
        gal=["liner-haogenplast-classic-anoixto-mple", "liner-haogenplast-classic-ammos", "liner-haogenplast-classic-skouro-gkri",
             "liner-haogenplast-3d-mple", "liner-haogenplast-matrix-asimi", "liner-haogenplast-stoneflex-ammos", "liner-haogenplast-snapir-mple"],
        rel=["liner", "overflow", "deck", "light"])

    P["steps"] = S(
        slug="pool-steps", short="Pool steps", kicker="Equipment",
        title="Pool steps and stainless steel ladders in a prefab pool",
        desc="Full-width steps, corner steps or a stainless ladder? How steps are built in a prefab pool and finished with the same liner as the rest of the pool.",
        h1="Steps and ladders: how you get into the pool",
        lead="The way into the pool shapes how you use it. Wide steps become seating; a stainless ladder keeps all the space for swimming.",
        hero="esoterika-skalia-pisina-gkri-liner",
        facts=[("3 types", "of entry"), ("anti-slip", "liner on steps")],
        secs=[
            ("Full-width steps", """<p>Like a small amphitheatre at one end of the pool. You sit, children play, older people get in easily. They need a little more pool length, since they take water away from swimming.</p>"""),
            ("Corner steps", """<p>A triangular or rectangular step in one corner. It keeps most of the pool free and works well in small pools.</p>{{ph:skalia-gonias-pisina-prokat}}"""),
            ("Stainless ladder", """<p>The simplest option: a stainless steel ladder fixed into the paving around the pool. It takes no space in the water. We often add one opposite the steps.</p>{{ph:skala-inox-pisina-prokat}}"""),
            ("How they are built in a prefab pool", """<p>Steps are set inside the frame before the liner, and the liner covers them like the rest of the interior. There are no joints between different materials for water to get into. On the edges we use anti-slip liner or a contrasting strip so each step is visible underwater.</p>"""),
        ],
        rel=["safety", "liner", "prokat"])

    P["filter"] = S(
        slug="pool-filtration", short="Filtration", kicker="Equipment",
        title="Pool filter and pump: how the water stays clean",
        desc="How pool filtration works: pump, sand or glass filter, running hours, backwashing and why a variable-speed pump saves electricity.",
        h1="Filtration: the heart that keeps the water clear",
        lead="Clear water is water that passes through the filter several times a day. The pump moves it; the filter keeps out what should not be there.",
        hero="stomia-epistrofis-liner-ammou",
        facts=[("4–6 hours", "typical daily run"), ("weekly", "backwash")],
        secs=[
            ("The water's route", """<p>Skimmer or channel and main drain → pump strainer → pump → filter → (heater, salt cell) → return jets. Each part goes in that order in the plant room, as close to the pool as possible.</p>"""),
            ("Sand or glass filter", """<p>Most filters are tanks of quartz sand or recycled crushed glass. Water passes from top to bottom and particles stay in the media. Glass filters a little finer and lasts longer. Once a week, or when the pressure rises, you backwash: water runs in reverse and flushes the dirt to drain.</p>"""),
            ("How many hours a day", """<p>The aim is for the whole volume to pass through the filter at least once or twice a day in summer. For a family pool that usually means four to six hours, more in a heatwave or with many bathers. A timer in the control panel makes it automatic.</p>"""),
            ("Variable-speed pump", """<p>It runs for longer but at low speed, so it uses far less electricity and is almost silent. It speeds up only to backwash or to feed an overflow channel. In a pool that runs all summer, the difference shows on the bill.</p>"""),
        ],
        faq=[("Do I also need a robot cleaner?", "It is not essential, but it saves time. A robot cleans floor and walls and has its own filter.")],
        rel=["salt", "maint", "skimmer", "overflow"])

    P["salt"] = S(
        slug="salt-chlorination", short="Salt chlorination", kicker="Equipment",
        title="Salt chlorination: a salt pool instead of chlorine by hand",
        desc="How salt chlorination works, how much salt goes in, whether it stings the eyes, how it pairs with automatic pH and what it means for the liner.",
        h1="Salt chlorination: the pool makes its own chlorine",
        lead="With a salt system you add salt to the pool once, and a unit in the plant room turns it into chlorine, a little at a time, every day.",
        hero="pisina-skimmer-mple-liner-gemisma",
        facts=[("~4 g/l", "salt in the water"), ("~10×", "less salty than the sea")],
        secs=[
            ("How it works", """<p>Water flows through a cell with electrodes. The current splits the salt and produces free chlorine, which disinfects the water. The chlorine then turns back into salt. So the salt is not used up; you top it up only when water leaves, for example when backwashing.</p>"""),
            ("How the water feels", """<p>The water has a little salt, much less than the sea. Most people cannot taste it. Eyes sting less and there is no strong chlorine smell, because chlorine is made steadily, without peaks.</p>"""),
            ("With automatic pH control", """<p>Salt chlorination slowly pushes the pH up. A dosing pump that measures and corrects pH closes the loop: the water stays balanced without daily testing. That also protects the {{k:liner|liner}}.</p>"""),
            ("What to watch", """<ul class="ticks"><li>Metal parts (ladders, lights) must be stainless of a suitable grade.</li><li>The cell is descaled once or twice a year, especially with hard water.</li><li>In great heat or after a party, a chlorine shock helps.</li></ul>"""),
        ],
        faq=[("Is a salt pool a chlorine-free pool?", "No. It is disinfected with chlorine; the chlorine is simply made from the salt inside the unit instead of being added by you.")],
        rel=["filter", "maint", "liner"])

    P["light"] = S(
        slug="pool-lighting", short="Lighting", kicker="Equipment",
        title="LED pool lighting: lights, colours and the garden",
        desc="How many LED lights a pool needs, where they go, white or RGB light, lighting the coping and garden, and safety with low voltage.",
        h1="Pool lighting: a second pool, after dark",
        lead="On summer evenings we spend more time around the pool than in it. Good lighting makes it the best spot of the house.",
        hero="led-fotismos-pisina-prokat-nychta",
        facts=[("12 V", "low voltage"), ("LED", "low consumption")],
        secs=[
            ("How many lights", """<p>An 8 × 4 m pool usually needs two lights on one long side, facing away from the house so they do not dazzle. Larger pools and overflow pools get more. Lights are fitted into the panels before the liner, with watertight flanges.</p>"""),
            ("White or colours", """<p>White light shows the true colour of the liner. RGB lights change colour by remote or app. With dark liners, white or cool blue gives the most elegant result.</p>{{ph:pisina-liner-psifida-deck-fotismos}}"""),
            ("Safety", """<p>Lights run at 12 V through a safety transformer in the plant room, and the panel has a residual-current device. You change a lamp without draining the pool: the fitting comes out with enough cable to reach the surface.</p>"""),
            ("Beyond the water", """<p>Low lights on the deck steps, at the base of plants or under the coping of a {{k:raised|raised pool}} finish the picture and help you see where you step.</p>{{ph:pisina-skouro-liner-kipos-fotismos}}"""),
        ],
        gal=["pisina-prokat-limnos-sousouroupo", "yperypsomeni-pisina-deck-nychta"],
        rel=["colours", "deck", "raised"])

    P["heat"] = S(
        slug="pool-heating", short="Heating", kicker="Equipment",
        title="Pool heating: heat pump, solar and a pool cover",
        desc="How to heat a prefab pool: heat pump, solar collectors and an insulating cover. How to stretch the swimming season in Greece by about two months.",
        h1="Pool heating: swimming from April to October",
        lead="In Greece the water is warm from June to September. With a little help the season lasts two months longer.",
        hero="pisina-prokat-limnos-sousouroupo",
        facts=[("+2 months", "season"), ("cover", "the first step")],
        secs=[
            ("Cover first", """<p>The biggest heat loss is evaporation from the surface, especially at night. A {{k:cover|cover}} at night keeps the day's warmth. Before you think about heating, think about a cover.</p>"""),
            ("Heat pump", """<p>The most common solution. It works like an air conditioner in reverse: it takes heat from the air and gives it to the water, delivering several units of heat for each unit of electricity. It goes after the filter, outdoors, where air flows freely. In April and October, while the air is still mild, it runs very efficiently.</p>"""),
            ("Solar collectors", """<p>Black pipes or panels on a roof, through which pool water flows. They use no electricity, but need an area of about half the pool and plenty of sun. A good option for houses with a free south-facing roof.</p>"""),
            ("Which option for which pool", """<p>Small pool or spa: a small heat pump, quick results. Large family pool: a cover plus a heat pump with enough output. Holiday lets: a heat pump so the pool opens from Easter. Dark {{k:colours|liners}} help a little too.</p>"""),
        ],
        rel=["cover", "colours", "winter"])

    P["cover"] = S(
        slug="pool-cover", short="Pool cover", kicker="Equipment",
        title="Pool covers: solar, winter and safety covers explained",
        desc="Types of pool cover: a solar bubble cover for warmth and less evaporation, a winter cover for clean water, and a safety cover for children.",
        h1="Pool cover: three covers, three jobs",
        lead="'Cover' means three different things. Each solves a different problem, and many pools need two of them.",
        hero="xylini-stefani-pisinas-konta",
        facts=[("up to 70%", "less evaporation"), ("fewer", "leaves & dust")],
        secs=[
            ("Solar cover", """<p>A bubble sheet that floats on the water. It holds heat and greatly reduces evaporation, so you top up less water. It rolls onto a reel at the end of the pool. Use it at night and on days you do not swim.</p>"""),
            ("Winter cover", """<p>A sheet stretched over the pool and fixed to the coping or deck. It keeps out leaves and light, and so algae. In spring the pool starts with much less work. See {{k:winter|the pool in winter}}.</p>"""),
            ("Safety cover", """<p>Strong fabric or slats that carry a person's weight and lock. It blocks access to the water when nobody is watching. There are also automatic slatted covers that close at the turn of a key. More on {{k:safety|pool safety}}.</p>"""),
            ("Plan it in", """<p>A cover reel needs space at the end of the pool or under the deck. If we plan for it, we hide it. If it is added later, it usually stays in view.</p>"""),
        ],
        rel=["heat", "winter", "safety", "maint"])

    P["deck"] = S(
        slug="pool-deck", short="Deck & surround", kicker="Surroundings",
        title="Pool deck, coping and paving around the pool",
        desc="What goes around a pool: timber or composite decking, marble, stone, tiles or artificial grass. Coping, falls, drainage and the width of the surround.",
        h1="Deck and surround: where you live when you are not swimming",
        lead="The pool is the water. The experience is around it: where you lay your towel, where you walk barefoot, where the sun loungers go.",
        hero="pisina-anthraki-liner-skalia",
        facts=[("≥1.2 m", "minimum surround width"), ("1–2%", "fall for rainwater")],
        secs=[
            ("Coping", """<p>The first piece after the water. It must be non-slip, stay cool enough in the sun and have a rounded edge. Textured marble, cast stone and timber are the usual choices.</p>{{ph:marmarini-stefani-pisinas}}"""),
            ("Timber or composite decking", """<p>Warm to look at, cool underfoot. Timber needs oiling every year; composite (wood fibre with polymer) almost nothing. Both sit on a frame that can hide pipes, a cover reel or even the plant room.</p>{{ph:deck-pisinas-kataskevi-spiti}}"""),
            ("Stone, tile, grass", """<p>Stone slabs or outdoor tiles with an anti-slip finish suit island houses. Artificial grass up to the coping feels like a garden and does not turn muddy. Real lawn needs a gap, as it carries soil into the water.</p>{{ph:pisina-prokat-xylini-stefani-gazon}}"""),
            ("Falls and drainage", """<p>The surround falls slightly away from the pool so rain and garden water stay out. In an {{k:overflow|overflow pool}} it is the opposite: the paving falls towards the grating.</p>"""),
        ],
        rel=["skimmer", "light", "safety", "colours"])

    P["renov"] = S(
        slug="prefab-pool-renovation", short="Pool renovation", kicker="Renovation",
        title="Prefab pool renovation: new liner, equipment and coping",
        desc="Renovating an old prefab pool: new liner, pump and filter, LED lights, coping and deck. What we check first and the right order of works.",
        h1="Prefab pool renovation: an old pool made new",
        lead="A pool that is 15 or 20 years old does not need to be demolished. The galvanised frame is usually sound. We replace what has aged around it, in the right order.",
        hero="pisina-liner-psifida-deck-fotismos",
        facts=[("same", "frame, no digging"), ("one", "team for every job")],
        secs=[
            ("Site check first", """<p>Before talking colours we check the basics: frame, braces, flanges at the inlets, pipework and plant room. If the pool loses water, we find the {{k:leak|leak}} first, because a new liner over a dripping pipe makes no sense.</p>"""),
            ("What usually changes", """<ul class="ticks"><li><b>Liner.</b> The most visible part. See {{k:reline|liner replacement}} and the {{k:membrane|membrane options}}.</li><li><b>Pump and filter.</b> A variable-speed pump uses far less power than an old single-speed one.</li><li><b>Disinfection.</b> Many owners switch to {{k:salt|salt chlorination}} during a renovation.</li><li><b>Lighting.</b> Old halogen lights become {{k:light|LED}} in the same niches.</li><li><b>Coping and {{k:deck|deck}}.</b> Cracked slabs and rotten boards are replaced together with the liner.</li></ul>"""),
            ("The right order", """<ol class="tl"><li>Drain and remove the old liner.</li><li>Repairs to frame, base and pipes.</li><li>New inlets, lights and skimmers where needed.</li><li>Underlay and new liner.</li><li>Fill, plant room, commissioning.</li><li>Coping and deck last, so trades do not walk on the new liner.</li></ol>{{ph:topothetisi-gkri-liner-pisina-prokat}}"""),
            ("Pools we did not build", """<p>We also renovate prefab pools from other makers once we have seen the frame and the liner profile. Send photos of the coping, the plant room and the inside of the pool for a first view. The price is given on request, in writing.</p>"""),
        ],
        faq=[("How long does a renovation take?", "The liner alone takes a few days. With plant room, lights and coping, we give the schedule after the site visit, depending on the works."),
             ("When is the best time?", "Autumn and winter: the pool is not in use and it is ready by spring.")],
        rel=["reline", "leak", "membrane", "colours"])

    P["leak"] = S(
        slug="liner-pool-leak", short="Pool leak", kicker="Repair",
        title="Leak in a liner pool: how we find it and repair it",
        desc="Is your pool losing water? How to tell evaporation from a leak, the bucket test, where liner pools usually leak and how the leak is repaired.",
        h1="Leak in a liner pool: evaporation or a hole?",
        lead="Every pool loses some water in summer. The question is whether it loses more than evaporates. A simple test shows it, and most leaks are fixed without a new liner.",
        hero="stomia-epistrofis-liner-ammou",
        facts=[("bucket test", "24 hours"), ("patch", "often without draining")],
        secs=[
            ("The bucket test", """<ol class="tl"><li>Fill a bucket with pool water and set it on the first step so it stays at the same temperature.</li><li>Mark the level inside the bucket and the pool level at the skimmer.</li><li>After 24 hours with the pump off, compare.</li></ol><p>If the pool dropped much more than the bucket, there is a leak. Repeat with the pump on: if the gap grows, the leak is probably in the pressure pipes.</p>"""),
            ("Where it usually is", """<ul class="ticks"><li>Around the flanges of skimmers, inlets and lights.</li><li>At the corners of steps, where the liner works hardest.</li><li>Where something sharp was dropped.</li><li>In the pipes and joints of the plant room.</li></ul><p>A drop of dye near the suspect spot, in still water, shows whether it is drawn outwards.</p>{{ph:skimmer-se-galvanismeno-panel}}"""),
            ("How it is repaired", """<p>Small tears close with a patch of the same material, often under water. Flanges and gaskets are changed with the level lowered. When the liner has many worn spots or has hardened, a patch only buys time and the real fix is a {{k:reline|liner replacement}}.</p>"""),
            ("Do not drain it yourself", """<p>A liner pool is not drained 'to have a look'. Without water the liner can shift and, in wet ground, outside pressure loads the walls. Call us before you open the drain.</p>"""),
        ],
        faq=[("How much water loss is normal?", "In summer, with sun and wind, a few millimetres a day is evaporation. More than that, or loss in winter too, needs a check."),
             ("Do you repair pools by other makers?", "Yes, liner pools. Send photos and the result of the bucket test.")],
        rel=["reline", "renov", "liner", "maint"])

    P["membrane"] = S(
        slug="liner-or-reinforced-membrane", short="Liner or membrane", kicker="Liner",
        title="Pool liner or reinforced membrane? Thickness, strength, use",
        desc="Pool liner or 1.5 mm reinforced PVC membrane: thickness, reinforcement, on-site welding, anti-slip ranges and where each one fits.",
        h1="Liner or reinforced membrane: what goes into your pool",
        lead="Both are PVC and both make the pool watertight. The difference is thickness, reinforcement and how they are fitted. Which one fits depends on the shape and use of the pool.",
        hero="liner-haogenplast-3d-mple",
        facts=[("1.5 mm", "reinforced membrane"), ("10 years", "written warranty")],
        secs=[
            ("Bag liner", """<p>The classic liner is made in the factory to the pool's size, as one bag, and hangs from a profile at the top of the wall. It is quick to fit and suits simple rectangular shapes.</p>"""),
            ("Reinforced membrane", """<p>A reinforced membrane has a polyester mesh inside and is about 1.5 mm thick. It comes in rolls and is hot-air welded on site. That lets it cover steps, benches, {{k:overflow|overflow}} channels and odd corners without wrinkles. It takes knocks and heavy use better.</p>{{ph:topothetisi-gkri-liner-pisina-prokat}}"""),
            ("Ranges and textures", """<ul class="ticks"><li><b>Plain colours</b>, for clean water colours. See {{k:colours|liner colours}}.</li><li><b>Printed</b>, with a mosaic or stone look.</li><li><b>Textured 3D</b>, anti-slip for steps and shallow areas.</li></ul>{{ph:liner-haogenplast-stoneflex-ammos}}"""),
            ("What we suggest", """<p>For a pool with inside steps, a bench or an overflow edge, reinforced membrane. For a simple rectangle with a stainless ladder, both work. At {{k:reline|liner replacement}} you can switch from one to the other once we have checked the profile.</p>"""),
        ],
        faq=[("Which lasts longer?", "With good water chemistry both outlast the warranty. Reinforced membrane copes better with knocks and heavy foot traffic."),
             ("Is a liner slippery?", "Smooth ranges are a little slippery when wet. For steps and shallow areas we suggest a textured anti-slip range.")],
        rel=["liner", "colours", "reline", "steps"])

    from content_en3 import more3
    P.update(more3())
    return P
