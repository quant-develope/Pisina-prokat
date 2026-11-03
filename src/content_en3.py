"""English pages, part 3: planning guides, projects, areas, questions, contact, privacy."""


def S(**kw):
    kw.setdefault("article", True)
    return kw


def _projects(p, B):
    groups = [("Finished pools", 0), ("During construction", 1)]
    names = [
        ["pisina-prokat-veranta-thea-thalassa", "pisina-prokat-limnos-petrino-spiti", "pisina-prokat-limnos-sousouroupo",
         "pisina-yperxeilisis-anthraki-liner", "pisina-yperxeilisis-thea-xorio", "pisina-prokat-deck-xaplostres-thea",
         "pisina-anthraki-liner-skalia", "pisina-skouro-liner-xylino-deck", "pisina-skouro-liner-kipos-fotismos",
         "pisina-prokat-xylini-stefani-gazon", "yperypsomeni-pisina-kanapes-kipos", "yperypsomeni-pisina-deck-nychta",
         "spa-pisina-prokat-limnos-veranta", "led-fotismos-pisina-prokat-nychta", "pisina-liner-psifida-deck-fotismos",
         "tirkouaz-nero-leuko-liner"],
        ["panels-pisinas-mesa-stin-ekskafi", "galvanismena-panels-pisinas-seira", "trigona-antistirixis-panels-pisinas",
         "skeletos-kanaliou-yperxeilisis-pisina", "skeletos-yperypsomenis-pisinas-solines", "vasi-dapedo-pisinas-prokat",
         "skalia-gonias-pisina-prokat", "topothetisi-gkri-liner-pisina-prokat", "skalia-pisinas-liner-leuko",
         "pisina-prokat-prin-to-nero", "gemisma-nerou-liner-ammou-pisina", "pisina-skimmer-mple-liner-gemisma",
         "liner-psifida-pisina-gemisma", "deck-pisinas-kataskevi-spiti", "mikri-pisina-prokat-skalia-thea"]]
    out = """<div class="phead phead-s"><div class="w">%s<p class="eyebrow">Photos from our work</p><h1>Projects: prefab pools we have built</h1>
<p class="lead">Every photo is from our own work in Attica, on the islands and on the mainland. Tap a photo to see it large. We have built pools on Limnos, Mykonos, Rhodes, Corfu, Salamina, in Trikala and in many homes across Attica.</p></div></div>""" % B.crumbs(p)
    for h, i in groups:
        out += '<section class="band"><div class="w"><h2>%s</h2>%s</div></section>' % (h, B.gallery(names[i], "en"))
    return out


def _areas(p, B):
    keys = ["areas_attiki", "areas_kyklades", "areas_dodekanisa", "areas_ionio", "areas_aigaio", "areas_thessalia"]
    cards = "".join('<a class="rc" href="%s">%s<span><b>%s</b><small>%s</small></span></a>' % (
        B.path_of("en", k), B.pic(B.PAGES[("en", k)]["hero"], "en", "(min-width: 980px) 30vw, 50vw", zoom=False, alt=B.PAGES[("en", k)]["h1"]),
        B.PAGES[("en", k)]["short"], B.PAGES[("en", k)]["card"]) for k in keys)
    return """<div class="phead phead-s"><div class="w">%s<p class="eyebrow">Where we build</p><h1>Areas: prefab pools across Greece</h1>
<p class="lead">We are based in Kallithea, Athens, but the panels travel. Every region has its own conditions: wind, ground, water, access, ferries. Here is what that means for your pool.</p></div></div>
<section class="band"><div class="w"><div class="rcs rcs-3">%s</div></div></section>
<section class="band band-soft"><div class="w w-n"><h2>What if my area is not listed?</h2><p>We build all over Greece. Send us the location and a few photos of the plot on WhatsApp or through the form, and we will tell you how we organise transport and the team.</p></div></section>""" % (B.crumbs(p), cards)


def _faq_page(p, B):
    return """<div class="phead phead-s"><div class="w">%s<p class="eyebrow">Answers</p><h1>Prefab pool questions and answers</h1>
<p class="lead">The questions we hear most on the phone and on site visits, with short answers and links for anyone who wants more.</p></div></div>""" % B.crumbs(p)


def _contact(p, B):
    return """<div class="phead phead-s"><div class="w">%s<p class="eyebrow">Contact</p><h1>Contact us about your pool</h1>
<p class="lead">Phone, WhatsApp, Viber, email or the form below. The quickest start is two or three photos of the plot and a rough size. We speak English.</p></div></div>
<section class="band"><div class="w cgrid">
 <div class="cbox"><h2>Details</h2><p><b>Pisina Prokat - Spartakos</b> (Spartakos Pools)<br>Xenofontos 112, 176 74 Kallithea, Attica, Greece</p>
 <p>Phone: <a href="tel:+302121048320">+30 212 104 8320</a><br>Mobile, WhatsApp, Viber: <a href="https://wa.me/306936505824">+30 693 650 5824</a><br>Email: <a href="mailto:pisina.gr@gmail.com">pisina.gr@gmail.com</a></p>
 <p>Monday–Saturday. Site visits by appointment.</p><p><a class="btn btn-o" href="https://maps.google.com/?cid=370785818317058797" rel="noopener">Open in Google Maps</a></p></div>
 <div class="cbox"><h2>What to send us</h2><ul class="ticks"><li>Area or island.</li><li>The rough size you have in mind.</li><li>Photos of the spot from two or three angles.</li><li>Whether a lorry and digger can get in.</li><li>When you would like to swim.</li></ul>
 <p>The price is given on request, in writing, for your specific pool.</p></div>
</div></section>""" % B.crumbs(p)


def _privacy(p, B):
    return """<div class="phead phead-s"><div class="w">%s<h1>Privacy and use of photos</h1></div></div>
<section class="band"><div class="w w-n prose">
<h2>Who is responsible</h2><p>This website belongs to Spartakos Pools (Πισίνες Σπάρτακος), Xenofontos 112, 176 74 Kallithea, Greece. For anything about your data, write to pisina.gr@gmail.com.</p>
<h2>What we collect</h2><p>Only what you send with the form: name, phone and whatever else you write, plus the page it was sent from. The message reaches our inbox as an email via Cloudflare. We use no advertising cookies or tracking tools.</p>
<h2>How long we keep it</h2><p>As long as needed to reply and, if we work together, as long as the law requires for job records. You can ask us to delete it at any time.</p>
<h2 id="photos">Photos</h2><p>Project photos on this site are our own and protected by copyright (© Spartakos Pools). You may share them with a link to the page. For any other use, such as an article or an advert, ask for permission at pisina.gr@gmail.com. Liner samples are photos from the manufacturer, Haogenplast.</p>
</div></section>""" % B.crumbs(p)


def _area(slug, short, card, title, desc, h1, lead, hero, facts, secs, faq=None):
    return dict(slug="areas/" + slug, short=short, card=card, kicker="Area", title=title, desc=desc, h1=h1, lead=lead,
                hero=hero, facts=facts, secs=secs, faq=faq or [], parent="areas", rel=["areas", "stages", "permit", "contact"])


def more3():
    P = {}
    P["size"] = S(
        slug="pool-size", short="Pool size", kicker="Planning",
        title="What size of pool do I need? Dimensions and depth",
        desc="How to choose pool size and depth: for swimming, for a family, for a small garden. Common prefab pool sizes and what changes as the pool grows.",
        h1="Pool size: start from how you will use it",
        lead="The most common question on a site visit is 'how big should we go?'. The answer is not 'as big as fits' but 'as big as you need'.",
        hero="pisina-prokat-deck-xaplostres-thea",
        facts=[("8 × 4 m", "the most common"), ("1.10–1.50 m", "depth at the walls")],
        secs=[
            ("For cooling off and play", """<p>If the pool is for cooling off and for children to play, 5–6 m long and 3 m wide is enough. A depth of 1.10–1.20 m is ideal: every adult can stand, and water volleyball works. See also {{k:mini|small pool}}.</p>"""),
            ("For swimming", """<p>To swim without turning all the time, length matters more than width. From 10 m upwards your stroke finds a rhythm. A long, narrow 10–12 × 3 m pool swims better than an 8 × 5 m one with the same water.</p>"""),
            ("For family and friends", """<p>8 × 4 m is the most common size because it holds six to eight people comfortably, has room for steps and does not need oversized equipment. We often add wide steps for seating.</p>{{ph:pisina-prokat-limnos-petrino-spiti}}"""),
            ("What changes with size", """<ul class="ticks"><li>Above 50 m² the {{k:permit|permit}} process changes.</li><li>Water volume sets the pump, filter and heating.</li><li>Surface area sets the number of skimmers, the cover and evaporation.</li><li>The surround needs at least another metre all round.</li></ul>"""),
        ],
        faq=[("How deep for diving?", "Head-first diving needs far more depth than a home pool has. For home pools we advise no diving and mark it on the coping.")],
        rel=["mini", "permit", "cost", "skimmer"])

    P["permit"] = S(
        slug="pool-permit", short="Pool permit", kicker="Planning",
        title="Pool permit in Greece: small-scale works up to 50 m²",
        desc="Do you need a permit for a prefab pool in Greece? When a small-scale works approval is enough, what the engineer does, boundary distances and island rules.",
        h1="Pool permit in Greece: what a prefab pool needs",
        lead="A pool is a structure and needs approval. For most private pools the process is simpler than people fear.",
        hero="pisina-prokat-prin-to-nero",
        facts=[("≤ 50 m²", "small-scale works approval"), ("engineer", "files the application")],
        secs=[
            ("Pools up to 50 m²", """<p>For a pool with up to 50 m² of water surface on a plot with a legal building, Greek law provides for a small-scale works approval (έγκριση εργασιών μικρής κλίμακας). A civil engineer submits it online with a survey and drawings. It is quicker than a full building permit.</p>"""),
            ("Over 50 m²", """<p>Larger pools and special cases (holiday accommodation, protected areas) need a permit with a fuller file. Your engineer tells you from the start which case applies to your plot.</p>"""),
            ("What is checked", """<ul class="ticks"><li>The pool's distance from the plot boundaries.</li><li>That the building on the plot is legal or regularised.</li><li>Local rules: traditional settlements, the foreshore, archaeological zones.</li></ul>
<p>On the islands, especially the {{k:areas_kyklades|Cyclades}}, there are often extra rules on the form and materials of the surround.</p>"""),
            ("What we do", """<p>We give your engineer the drawings and the pool details: sizes, depths, plant room location. If you have no engineer, we can introduce colleagues who prepare these files often. The build starts once the approval is in your hands.</p>"""),
        ],
        faq=[("Is this legal advice?", "No. Rules change and each plot has its own terms. The final word belongs to the engineer who signs the file.")],
        rel=["size", "time", "stages", "rentals"])

    P["time"] = S(
        slug="build-time", short="Build time", kicker="Planning",
        title="How long does it take to build a prefab pool?",
        desc="How long building a prefab pool takes: approval, ordering materials, work on site and filling. What causes delays and how to be ready for summer.",
        h1="Build time: from the first call to the first swim",
        lead="The work on site is the quickest part. Most of the time goes on paperwork and on the spring queue.",
        hero="gemisma-nerou-liner-ammou-pisina",
        facts=[("a few weeks", "work on site"), ("autumn", "the best time to start")],
        secs=[
            ("Where the time goes", """<ol class="tl"><li><b>Survey and proposal.</b> One or two weeks from first contact.</li>
<li><b>Approval.</b> Depends on the file and the office; usually the longest part.</li>
<li><b>Materials.</b> Panels, liner and equipment are ordered while the approval runs.</li>
<li><b>Work on site.</b> From digging to filling, a few weeks for a typical pool.</li>
<li><b>Surround.</b> Coping, decking, planting: in parallel or straight after.</li></ol>"""),
            ("What causes delays", """<ul class="ticks"><li>Rock in the excavation that did not show.</li><li>Rain while digging.</li><li>Access: narrow lanes, steps, ferries to islands.</li><li>Design changes after materials are ordered.</li></ul>"""),
            ("How to be ready for summer", """<p>Start in autumn or winter. We have more time then, the approval runs without pressure and the pool is built in spring, before the heat. People who call us in June usually swim in August, or the following year.</p>{{ph:stomia-epistrofis-liner-ammou}}"""),
        ],
        rel=["stages", "permit", "rentals", "cost"])

    P["cost"] = S(
        slug="what-sets-the-price", short="What sets the price", kicker="Planning",
        title="Prefab pool price in Greece: what sets the cost",
        desc="Prefab pool price on request. The factors behind the cost: size, circulation system, liner, equipment, ground, access and the surround.",
        h1="Prefab pool price: what goes into the bill",
        lead="We do not publish prices, because two pools of the same size can cost very different amounts. The price is given on request, in writing, after a site survey. Here is what affects it.",
        hero="pisina-prokat-xylini-stefani-gazon",
        facts=[("price", "on request"), ("written", "itemised quote")],
        secs=[
            ("The pool itself", """<ul class="ticks"><li><b>Size and depth</b>: more panels, more liner, more digging.</li><li><b>System</b>: an {{k:overflow|overflow pool}} needs a channel, tank and larger plant room than a {{k:skimmer|skimmer pool}}.</li><li><b>Steps</b>: full-width internal steps versus a stainless ladder.</li><li><b>Liner</b>: plain, anti-slip or patterned.</li></ul>"""),
            ("The equipment", """<p>Fixed or variable-speed pump, filter, salt chlorination, automatic pH, lighting, heating, cover. You can start with the essentials and add later, as long as the pipework is planned from the beginning.</p>"""),
            ("Your site", """<p>Soil or rock, flat or {{k:slope|sloping}} plot, access for a digger, distance from the road, island or mainland. We only see these on the survey, which is why the price comes after it.</p>"""),
            ("What our quote includes", """<p>Itemised: excavation, base, frame, liner, plumbing, plant room, equipment, filling and handover. Anything not included (for example the engineer's file or decking) is stated clearly, so you can compare fairly.</p>"""),
        ],
        faq=[("Can I get a rough price on the phone?", "We can tell you whether what you have in mind is realistic for your plot. We give the price in writing after the survey, so it does not need to change later.")],
        rel=["size", "skimmer", "overflow", "time"])

    P["safety"] = S(
        slug="pool-safety", short="Pool safety", kicker="Planning",
        title="Pool safety for children: fencing, covers and rules",
        desc="Safety at a home pool: fencing, safety covers, anti-slip steps, safe suction fittings and supervision rules for children.",
        h1="Pool safety: design, equipment and habits",
        lead="No structure replaces an adult's eyes. But it can make mistakes harder. This is what we build into the pools we make.",
        hero="skala-inox-pisina-prokat",
        facts=[("supervision", "always"), ("anti-slip", "liner on steps")],
        secs=[
            ("Fence and gate", """<p>A fence round the pool with a self-closing gate is the most effective measure for small children. Clear glass options keep the view.</p>"""),
            ("Safety cover", """<p>When the pool is not in use, a {{k:cover|safety cover}} that carries weight and locks cuts off access to the water. Automatic slatted covers close at the press of a button.</p>"""),
            ("In the pool", """<ul class="ticks"><li>Anti-slip liner on steps and shallow areas.</li><li>Anti-entrapment suction covers, and two floor drains instead of one.</li><li>Depth markings on the coping.</li><li>Handrails on {{k:steps|ladders}}.</li></ul>"""),
            ("Habits", """<p>One named adult watching the children whenever they are near the water, without a phone. Swimming lessons early. No head-first diving in a home pool. A ring buoy and a phone near the pool.</p>"""),
        ],
        rel=["cover", "steps", "raised", "maint"])

    P["maint"] = S(
        slug="pool-maintenance", short="Maintenance", kicker="After the build",
        title="Pool maintenance: what to do every week and every year",
        desc="A practical maintenance guide for a prefab liner pool: weekly checks, pH and chlorine, the filter, cleaning, and the once-a-year jobs.",
        h1="Pool maintenance: half an hour a week",
        lead="A well-built pool does not need much work. It needs a little, regularly. This is the list we leave with our clients.",
        hero="tirkouaz-nero-leuko-liner",
        facts=[("7.2–7.6", "ideal pH"), ("30 min", "a week")],
        secs=[
            ("Every week", """<ul class="ticks"><li>Test pH and chlorine with strips or a digital tester.</li><li>Empty the skimmer baskets and pump strainer.</li><li>Vacuum the floor, or let the robot do it.</li><li>Backwash the filter if the pressure has risen.</li><li>Check the level: top up if it is below the middle of the skimmer.</li></ul>"""),
            ("Water chemistry, simply", """<p>pH comes first. If it is high, chlorine works poorly; if it is low, it wears the liner and metal parts. Keep it at 7.2–7.6, then adjust chlorine. With {{k:salt|salt chlorination}} and automatic pH, most of this happens by itself.</p>"""),
            ("The liner", """<p>Clean it with a soft brush. The waterline collects oils from sun cream; a liner cleaner removes them. No wire brushes, no solvents.</p>"""),
            ("Once a year", """<p>Check the pump and seals, descale the salt cell, change the filter media when needed (sand every few years, glass less often) and get ready for {{k:winter|winter}}.</p>"""),
        ],
        faq=[("How often do I change the water?", "A liner pool is not drained every year. The water renews gradually through top-ups and backwashing. Drain it fully only when a technician says so.")],
        rel=["filter", "salt", "winter", "reline"])

    P["winter"] = S(
        slug="pool-in-winter", short="The pool in winter", kicker="After the build",
        title="The pool in winter: closing, covering and spring opening",
        desc="What to do with a prefab pool in winter: do not drain it, lower the level, fit a cover, run the filter a few hours, and open easily in spring.",
        h1="The pool in winter: resting, not empty",
        lead="Everyone asks first: 'do we drain it?'. No. A liner pool stays full in winter. The water holds the liner in shape and balances the ground around it.",
        hero="pisina-prokat-limnos-petrino-spiti",
        facts=[("full", "all winter"), ("cover", "less work in spring")],
        secs=[
            ("Active or passive winter", """<p>In most of Greece we suggest an 'active' winter: the filter runs a few hours a day and disinfection stays low. In mountain areas or houses that close up, we prefer a 'passive' close with winterising chemicals and drained pipes.</p>"""),
            ("Steps for closing", """<ol class="tl"><li>Clean floor and walls.</li><li>Adjust pH and shock with chlorine.</li><li>Lower the level just below the skimmers if frost is likely.</li><li>Fit the winter {{k:cover|cover}}.</li><li>Set the timer to a few hours, or drain the pipes for a passive close.</li></ol>"""),
            ("Opening in spring", """<p>Remove the cover, top up, backwash, set pH and chlorine and increase the running hours. If the pool was covered, the water is ready in a few days. Without a cover, expect more cleaning.</p>"""),
        ],
        rel=["cover", "maint", "heat", "filter"])

    P["reline"] = S(
        slug="liner-replacement", short="Liner replacement", kicker="Renovation",
        title="Pool liner replacement: when and how it is done",
        desc="When a pool needs a new liner, the signs of wear, how replacement works step by step, how many days it takes and how to change the pool colour at the same time.",
        h1="Liner replacement: a new pool without digging",
        lead="The liner is the only part of a prefab pool that is eventually replaced. It takes a few days and is a chance to change colour.",
        hero="liner-psifida-pisina-gemisma",
        facts=[("a few days", "of work"), ("same", "frame")],
        secs=[
            ("Signs it is time", """<ul class="ticks"><li>The liner has hardened and cracks at the waterline.</li><li>Wrinkles that will not go, or liner pulling out of the profile.</li><li>Repeated small leaks.</li><li>The colour has faded a lot and you simply want a change.</li></ul>"""),
            ("How it is done", """<ol class="tl"><li>Drain the pool and remove the old liner.</li><li>Check frame, base and flanges; replace what is needed.</li><li>New underlay where needed.</li><li>Fit and weld the new liner.</li><li>Fill, new gaskets, final checks.</li></ol>{{ph:topothetisi-gkri-liner-pisina-prokat}}"""),
            ("A chance to upgrade", """<p>With the pool empty, it is the moment for LED lights, new jets, anti-slip steps or a different {{k:colours|liner colour}}. The same goes for a variable-speed pump and salt chlorination in the plant room.</p>"""),
            ("Pools by other builders too", """<p>We also replace liners in pools we did not build, once we have seen the frame and profile. Send us photos on WhatsApp for a first opinion.</p>"""),
        ],
        rel=["liner", "colours", "light", "maint"])

    P["projects"] = dict(slug="projects", short="Projects", hero="pisina-prokat-veranta-thea-thalassa", body=_projects,
                         title="Projects: photos of prefab pools we have built",
                         desc="Photos of prefab pools we have built on Limnos, in Attica and on the islands: finished pools, overflow and raised pools, and build stages.",
                         h1="Projects", rel=["prokat", "overflow", "raised", "colours"])
    P["areas"] = dict(slug="areas", short="Areas", hero="pisina-yperxeilisis-thea-xorio", body=_areas,
                      title="Prefab pools in Attica, the islands and all of Greece",
                      desc="Where we build prefab pools: Attica, the Cyclades, the Dodecanese, the Ionian, the North Aegean and Thessaly. Conditions, transport and planning by region.",
                      h1="Areas")
    P["areas_attiki"] = _area(
        "attica", "Attica", "Northern, southern and eastern suburbs, and Salamina.",
        "Prefab pool in Attica: Athens suburbs and Salamina",
        "Building a prefab pool in Attica: small gardens, plots in Mesogeia and the southern suburbs, Salamina. Site visits from Kallithea, price on request.",
        "Prefab pool in Attica", "We are based in Kallithea, so Attica is our neighbourhood. Here the challenge is rarely distance; it is space: small gardens, narrow lanes, neighbours close by.",
        "pisina-prokat-xylini-stefani-gazon", [("same day", "site visit, often"), ("Salamina", "projects by ferry")],
        [("Small suburban gardens", """<p>In many Attica homes the pool has to fit beside a garden, parking and neighbours. A {{k:mini|small pool}} with corner steps works well there. Panels go through narrow gateways and the digger can be a compact one.</p>"""),
         ("Mesogeia, east and south Attica", """<p>On the larger plots of Mesogeia and the coast we often meet rock just below the surface. Then we look at shallower digging or a {{k:raised|raised pool}}. On the coast the wind brings sand, so a good cover and skimmer position matter.</p>"""),
         ("Salamina", """<p>We have built a pool on Salamina too. The ferry makes transport easy and the team commutes, so the build time is almost the same as in Attica.</p>"""),
         ("How we start", """<p>Send us the address and photos. In Attica the site visit is usually arranged within the same week.</p>{{ph:pisina-skouro-liner-kipos-fotismos}}""")])
    P["areas_kyklades"] = _area(
        "cyclades", "Cyclades", "Mykonos and the other islands, with meltemi wind and little water.",
        "Prefab pool in the Cyclades: Mykonos and the Aegean islands",
        "A prefab pool in the Cyclades: panels shipped by ferry, the meltemi wind, rock, water by tanker and building rules. We have built on Mykonos. Price on request.",
        "Prefab pool in the Cyclades", "In the Cyclades a pool is almost expected for a house or holiday let. The conditions are special, though: wind, rock, little water and ferries.",
        "pisina-prokat-veranta-thea-thalassa", [("Mykonos", "our project"), ("ferry", "for materials")],
        [("Shipping by ferry", """<p>Panels, liner and equipment are loaded onto a lorry in Piraeus or Rafina and arrive by ferry. Because a prefab pool is a set of stackable parts, transport is far simpler than for materials made on site. We have built a pool on Mykonos.</p>"""),
         ("Meltemi and salt air", """<p>The summer wind brings dust and raises evaporation. We place skimmers on the downwind side and recommend a {{k:cover|cover}}. Salty air calls for stainless steel of a suitable grade.</p>"""),
         ("Rock and slopes", """<p>Many plots are on a rocky {{k:slope|slope}}. A half-sunk, half-raised pool with an {{k:overflow|overflow edge}} towards the sea is often the most sensible answer.</p>"""),
         ("Water and rules", """<p>On many islands the first fill comes by tanker. A sensibly sized pool and a cover keep the year's water low. The Cyclades also have special building rules, which the engineer checks for the {{k:permit|approval}}.</p>""")])
    P["areas_dodekanisa"] = _area(
        "dodecanese", "Dodecanese", "Rhodes and nearby islands, with a long season.",
        "Prefab pool in the Dodecanese: Rhodes and the islands",
        "A prefab pool on Rhodes and in the Dodecanese: a long tourist season, pools for villas and holiday lets, materials shipped by ferry. Price on request.",
        "Prefab pool in the Dodecanese", "On Rhodes and the nearby islands the season runs from spring to late autumn. A pool here works for many months, so it is worth designing it for that.",
        "pisina-prokat-deck-xaplostres-thea", [("Rhodes", "our project"), ("April–October", "season")],
        [("A project on Rhodes", """<p>We have built a pool on Rhodes. Materials travel by ferry from Piraeus and the team stays on the island for the duration of the work.</p>"""),
         ("A pool for a long season", """<p>As the pool will run for many months, we recommend a variable-speed pump, {{k:salt|salt chlorination}} with automatic pH and a {{k:heat|heat pump}} for the shoulder months.</p>"""),
         ("Villas and holiday lets", """<p>Many owners here build to rent. See what we focus on in {{k:rentals|pool for holiday rentals}}: durable equipment, anti-slip steps and a look that photographs well.</p>{{ph:pisina-liner-psifida-deck-fotismos}}""")])
    P["areas_ionio"] = _area(
        "ionian-islands", "Ionian", "Corfu and the Ionian islands, green and rainier.",
        "Prefab pool in the Ionian: Corfu and the Ionian islands",
        "A prefab pool on Corfu and the Ionian islands: green gardens, winter rain, drainage, leaves and the right covers. Price on request.",
        "Prefab pool in the Ionian islands", "The Ionian is greener and wetter than the Aegean. Pools here usually sit in gardens with trees, and that changes a few choices.",
        "pisina-skouro-liner-kipos-fotismos", [("Corfu", "our project"), ("rain", "good drainage")],
        [("A project on Corfu", """<p>We have built a pool on Corfu. Transport goes by road to Igoumenitsa and from there by ferry.</p>"""),
         ("Rainwater", """<p>With more winter rain, drainage around the pool matters. We make sure water is led away from the walls and the surround falls outwards. See {{k:deck|deck and surround}}.</p>"""),
         ("Trees and leaves", """<p>Gardens with olive trees and cypresses mean leaves in the water. Two skimmers instead of one, a robot cleaner and a winter {{k:cover|cover}} make the difference. Dark liners suit the green landscape very well.</p>""")])
    P["areas_aigaio"] = _area(
        "north-aegean", "North Aegean", "Limnos and the islands of the north Aegean.",
        "Prefab pool on Limnos and in the North Aegean",
        "A prefab pool on Limnos and in the North Aegean: our 2023 project beside a stone house, a small spa pool, strong winds and ferry transport.",
        "Prefab pool on Limnos and in the North Aegean", "On Limnos in 2023 we built a pool beside a stone house, together with a small spa pool under the pergola. The photos are from there.",
        "pisina-prokat-limnos-petrino-spiti", [("2023", "project on Limnos"), ("spa", "small pool with hydromassage")],
        [("The Limnos project", """<p>The skimmer pool with a light liner sits beside the stone wall of the house, looking out to sea. A little further, under the reed pergola, is a small spa pool with massage jets.</p>{{ph:spa-pisina-prokat-limnos-veranta}}"""),
         ("Wind and climate", """<p>The north Aegean islands have strong winds and cooler nights. A {{k:cover|solar cover}} keeps the warmth, and the skimmers are positioned with the wind in mind.</p>"""),
         ("After dark", """<p>With lights in the pool and the pergola, the garden lives on after sunset. See {{k:light|pool lighting}}.</p>{{ph:pisina-prokat-limnos-sousouroupo}}""")])
    P["areas_thessalia"] = _area(
        "thessaly", "Thessaly & mainland", "Trikala and mainland Greece, with cold winters.",
        "Prefab pool in Trikala, Thessaly and mainland Greece",
        "A prefab pool in Thessaly and mainland Greece: our project in Trikala, hot summers, winter frost, heating and closing the pool correctly.",
        "Prefab pool in Thessaly and mainland Greece", "On the mainland, summers are very hot and winters cold. The pool has to cope with both.",
        "pisina-anthraki-liner-skalia", [("Trikala", "our project"), ("frost", "proper winterising")],
        [("A project in Trikala", """<p>We have built a pool in Trikala. On the mainland materials go by road straight to site, so the logistics are simple.</p>"""),
         ("Frost", """<p>Where winter brings frost, the pool is closed properly: level below the skimmers, drained pipes, winterising chemicals and a cover. Details in {{k:winter|the pool in winter}}. The pool is not drained.</p>"""),
         ("A longer season", """<p>With a {{k:heat|heat pump}} and a cover, the water is pleasant from May to late September, even where nights are cool.</p>""")])
    P["faq"] = dict(slug="faq", short="Questions", hero="xylini-stefani-pisinas-konta", body=_faq_page,
                    title="Prefab pool FAQ: liner, permits, upkeep and price",
                    desc="Answers about prefab pools in Greece: lifespan, permits, build time, liner, maintenance, winter, price on request and building on the islands.",
                    h1="Questions", faq_title="Questions and answers",
                    faq=[("What is a prefab pool?", "A permanent pool with walls of galvanised steel panels, lined inside with a watertight PVC liner. The parts are made in a factory and assembled on site."),
                         ("How long does it last?", "The frame lasts decades. The liner has a 10-year written warranty and is replaced without touching the frame."),
                         ("Do I need a permit?", "For a pool up to 50 m² a small-scale works approval filed by an engineer is usually enough. Larger or special cases need a permit."),
                         ("How quickly is it built?", "Work on site takes a few weeks. Most of the time goes on the approval."),
                         ("How much does it cost?", "The price is given on request, in writing, after a site survey, because it depends on size, system, equipment and site."),
                         ("Skimmer or overflow?", "A skimmer pool is simpler and cheaper to run. An overflow pool has water level with the paving and a mirror finish."),
                         ("Which liner colour should I choose?", "White for turquoise water, sand for a natural look, grey or charcoal for deep blue. We bring samples to your site."),
                         ("Do we drain the pool in winter?", "No. A liner pool stays full. We lower the level slightly if frost is likely and fit a cover."),
                         ("How much maintenance does it need?", "About half an hour a week: pH and chlorine tests, skimmer baskets, vacuuming, backwashing."),
                         ("Do you build on the islands?", "Yes. We have projects on Limnos, Mykonos, Rhodes, Corfu and Salamina."),
                         ("Do you replace liners in old pools?", "Yes, including pools by other builders, once we have seen the frame and profile."),
                         ("Do you speak English?", "Yes. Many of our clients live abroad and we talk in English by phone, email or WhatsApp.")],
                    rel=["prokat", "permit", "cost", "maint"])
    P["contact"] = dict(slug="contact", short="Contact", hero="pisina-prokat-deck-xaplostres-thea", body=_contact,
                        title="Contact | Pisina Prokat - Spartakos prefab pools, Kallithea, Athens",
                        desc="Contact us about a prefab pool: +30 212 104 8320, WhatsApp and Viber +30 693 650 5824, pisina.gr@gmail.com. Xenofontos 112, Kallithea, Athens.",
                        h1="Contact")
    P["privacy"] = dict(slug="privacy", short="Privacy", hero="tirkouaz-nero-leuko-liner", body=_privacy, noindex=True, no_form=True,
                        title="Privacy and use of photos | Pisina Prokat - Spartakos",
                        desc="How we handle the details you send through the form, and the terms for using the photos on this website.",
                        h1="Privacy")
    return P
