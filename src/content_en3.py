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
            ("For cooling off and play", """<p>If the pool is for cooling off and for children to play, 5–6 m long and 3 m wide is enough. A depth of 1.10–1.20 m is ideal: every adult can stand, and water volleyball works. See also small pool.</p>"""),
            ("For swimming", """<p>To swim without turning all the time, length matters more than width. From 10 m upwards your stroke finds a rhythm. A long, narrow 10–12 × 3 m pool swims better than an 8 × 5 m one with the same water.</p>"""),
            ("For family and friends", """<p>8 × 4 m is the most common size because it holds six to eight people comfortably, has room for steps and does not need oversized equipment. We often add wide steps for seating.</p>{{ph:pisina-prokat-limnos-petrino-spiti}}"""),
            ("What changes with size", """<ul class="ticks"><li>Above 50 m² the {{k:permit|permit}} process changes.</li><li>Water volume sets the pump, filter and heating.</li><li>Surface area sets the number of skimmers, the cover and evaporation.</li><li>The surround needs at least another metre all round.</li></ul>"""),
        ],
        faq=[("How deep for diving?", "Head-first diving needs far more depth than a home pool has. For home pools we advise no diving and mark it on the coping.")],
        rel=["permit", "cost", "skimmer"])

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
<p>On the islands, especially the Cyclades, there are often extra rules on the form and materials of the surround.</p>"""),
            ("What we do", """<p>We give your engineer the drawings and the pool details: sizes, depths, plant room location. If you have no engineer, we can introduce colleagues who prepare these files often. The build starts once the approval is in your hands.</p>"""),
        ],
        faq=[("Is this legal advice?", "No. Rules change and each plot has its own terms. The final word belongs to the engineer who signs the file.")],
        rel=["size", "time", "stages"])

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
        rel=["stages", "permit", "cost"])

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
