"""Greek pages, part 3: projects, areas, questions, contact, privacy."""


def S(**kw):
    kw.setdefault("article", True)
    return kw


def _projects(p, B):
    groups = [
        ("Ολοκληρωμένες πισίνες", ["pisina-prokat-veranta-thea-thalassa", "pisina-prokat-limnos-petrino-spiti", "pisina-prokat-limnos-sousouroupo",
                                   "pisina-yperxeilisis-anthraki-liner", "pisina-yperxeilisis-thea-xorio", "pisina-prokat-deck-xaplostres-thea",
                                   "pisina-anthraki-liner-skalia", "pisina-skouro-liner-xylino-deck", "pisina-skouro-liner-kipos-fotismos",
                                   "pisina-prokat-xylini-stefani-gazon", "yperypsomeni-pisina-kanapes-kipos", "yperypsomeni-pisina-deck-nychta",
                                   "spa-pisina-prokat-limnos-veranta", "led-fotismos-pisina-prokat-nychta", "pisina-liner-psifida-deck-fotismos",
                                   "tirkouaz-nero-leuko-liner"]),
        ("Στη διάρκεια της κατασκευής", ["panels-pisinas-mesa-stin-ekskafi", "galvanismena-panels-pisinas-seira", "trigona-antistirixis-panels-pisinas",
                                         "skeletos-kanaliou-yperxeilisis-pisina", "skeletos-yperypsomenis-pisinas-solines", "vasi-dapedo-pisinas-prokat",
                                         "skalia-gonias-pisina-prokat", "topothetisi-gkri-liner-pisina-prokat", "skalia-pisinas-liner-leuko",
                                         "pisina-prokat-prin-to-nero", "gemisma-nerou-liner-ammou-pisina", "pisina-skimmer-mple-liner-gemisma",
                                         "liner-psifida-pisina-gemisma", "deck-pisinas-kataskevi-spiti", "mikri-pisina-prokat-skalia-thea"]),
    ]
    out = """<div class="phead phead-s"><div class="w">%s<p class="eyebrow">Φωτογραφίες από τα έργα μας</p><h1>Έργα: πισίνες προκάτ που στήσαμε</h1>
<p class="lead">Όλες οι φωτογραφίες είναι από δικά μας έργα, σε Αττική, νησιά και ηπειρωτική Ελλάδα. Πατήστε σε μια φωτογραφία για να τη δείτε μεγάλη. Τα έργα τα κάναμε σε Λήμνο, Μύκονο, Ρόδο, Κέρκυρα, Σαλαμίνα, Τρίκαλα και σε πολλά σπίτια της Αττικής.</p></div></div>""" % B.crumbs(p)
    for h, names in groups:
        out += '<section class="band"><div class="w"><h2>%s</h2>%s</div></section>' % (h, B.gallery(names, "el"))
    return out


def _faq_page(p, B):
    return """<div class="phead phead-s"><div class="w">%s<p class="eyebrow">Απαντήσεις</p><h1>Συχνές ερωτήσεις για πισίνες προκάτ</h1>
<p class="lead">Οι ερωτήσεις που ακούμε πιο συχνά στο τηλέφωνο και στις αυτοψίες, με σύντομες απαντήσεις και σύνδεσμο για όποιον θέλει περισσότερα.</p></div></div>""" % B.crumbs(p)


def _contact(p, B):
    return """<div class="phead phead-s"><div class="w">%s<p class="eyebrow">Επικοινωνία</p><h1>Επικοινωνία: πείτε μας για τον χώρο σας</h1>
<p class="lead">Τηλέφωνο, WhatsApp, Viber, email ή η φόρμα παρακάτω. Η πιο γρήγορη αρχή είναι δυο-τρεις φωτογραφίες του χώρου και περίπου διαστάσεις.</p></div></div>
<section class="band"><div class="w cgrid">
 <div class="cbox"><h2>Στοιχεία</h2><p><b>Pisina Prokat - Spartakos</b> (Πισίνες Σπάρτακος)<br>Ξενοφώντος 112, 176 74 Καλλιθέα, Αττική</p>
 <p>Τηλέφωνο: <a href="tel:+302121048320">+30 212 104 8320</a><br>Κινητό, WhatsApp, Viber: <a href="https://wa.me/306936505824">+30 693 650 5824</a><br>Email: <a href="mailto:pisina.gr@gmail.com">pisina.gr@gmail.com</a></p>
 <p>Δευτέρα–Σάββατο. Αυτοψίες κατόπιν ραντεβού.</p><p><a class="btn btn-o" href="https://maps.google.com/?cid=370785818317058797" rel="noopener">Άνοιγμα στο Google Maps</a></p></div>
 <div class="cbox"><h2>Τι να μας στείλετε</h2><ul class="ticks"><li>Περιοχή ή νησί.</li><li>Περίπου διαστάσεις που σκέφτεστε.</li><li>Φωτογραφίες του σημείου από δύο-τρεις γωνίες.</li><li>Αν υπάρχει πρόσβαση για φορτηγό και εκσκαφέα.</li><li>Πότε θα θέλατε να κολυμπήσετε.</li></ul>
 <p>Η τιμή δίνεται κατόπιν επικοινωνίας, γραπτά, για τη συγκεκριμένη πισίνα.</p></div>
</div></section>""" % B.crumbs(p)


def _privacy(p, B):
    return """<div class="phead phead-s"><div class="w">%s<h1>Απόρρητο και χρήση φωτογραφιών</h1></div></div>
<section class="band"><div class="w w-n prose">
<h2>Ποιος είναι υπεύθυνος</h2><p>Ο ιστότοπος ανήκει στις Πισίνες Σπάρτακος, Ξενοφώντος 112, 176 74 Καλλιθέα. Για οτιδήποτε σχετικό με τα δεδομένα σας γράψτε στο pisina.gr@gmail.com.</p>
<h2>Τι δεδομένα συλλέγουμε</h2><p>Μόνο όσα μας στέλνετε με τη φόρμα: όνομα, τηλέφωνο και ό,τι άλλο γράψετε, μαζί με τη σελίδα από την οποία στάλθηκε. Το μήνυμα φτάνει ως email στη διεύθυνσή μας μέσω της Cloudflare. Δεν χρησιμοποιούμε cookies διαφήμισης ούτε εργαλεία παρακολούθησης.</p>
<h2>Πόσο τα κρατάμε</h2><p>Όσο χρειάζεται για να σας απαντήσουμε και, αν συνεργαστούμε, όσο ορίζει ο νόμος για τα έγγραφα της εργασίας. Μπορείτε να ζητήσετε διαγραφή όποτε θέλετε.</p>
<h2 id="photos">Φωτογραφίες</h2><p>Οι φωτογραφίες έργων στον ιστότοπο είναι δικές μας και προστατεύονται από πνευματικά δικαιώματα (© Πισίνες Σπάρτακος). Μπορείτε να τις μοιραστείτε με σύνδεσμο προς τη σελίδα. Για άλλη χρήση, π.χ. σε άρθρο ή διαφήμιση, ζητήστε άδεια στο pisina.gr@gmail.com. Τα δείγματα liner είναι φωτογραφίες του κατασκευαστή Haogenplast.</p>
</div></section>""" % B.crumbs(p)


def more3():
    P = {}
    P["projects"] = dict(slug="erga", short="Έργα", hero="pisina-prokat-veranta-thea-thalassa", body=_projects,
                         title="Έργα: φωτογραφίες από πισίνες προκάτ που κατασκευάσαμε",
                         desc="Φωτογραφίες από πισίνες προκάτ που στήσαμε σε Λήμνο, Αττική και νησιά: ολοκληρωμένες πισίνες, υπερχείλιση, υπερυψωμένες και στάδια κατασκευής.",
                         h1="Έργα", rel=["prokat", "overflow", "raised", "colours"])
    P["faq"] = dict(slug="erotiseis", short="Ερωτήσεις", hero="xylini-stefani-pisinas-konta", body=_faq_page,
                    title="Συχνές ερωτήσεις για πισίνες προκάτ και liner",
                    desc="Απαντήσεις για πισίνες προκάτ: διάρκεια ζωής, άδεια, χρόνος κατασκευής, liner, συντήρηση, χειμώνας, τιμή κατόπιν επικοινωνίας και κατασκευή σε νησιά.",
                    h1="Συχνές ερωτήσεις", faq_title="Ερωτήσεις και απαντήσεις",
                    faq=[("Τι είναι η πισίνα προκάτ;", "Μόνιμη πισίνα με τοιχώματα από γαλβανισμένα panels χάλυβα, ντυμένη εσωτερικά με στεγανό liner PVC. Τα κομμάτια φτιάχνονται σε εργοστάσιο και συναρμολογούνται στο έργο."),
                         ("Πόσα χρόνια κρατάει;", "Ο σκελετός δεκαετίες. Το liner έχει γραπτή εγγύηση 10 ετών και αλλάζει χωρίς να πειράξουμε τον σκελετό."),
                         ("Χρειάζομαι άδεια;", "Για πισίνα έως 50 m² αρκεί συνήθως έγκριση εργασιών μικρής κλίμακας από μηχανικό. Για μεγαλύτερες ή ειδικές περιπτώσεις χρειάζεται άδεια."),
                         ("Πόσο γρήγορα γίνεται;", "Οι εργασίες στο έργο κρατούν λίγες εβδομάδες. Τον περισσότερο χρόνο τον παίρνει η έγκριση."),
                         ("Πόσο κοστίζει;", "Η τιμή δίνεται κατόπιν επικοινωνίας, γραπτά, μετά την αυτοψία, γιατί εξαρτάται από μέγεθος, σύστημα, εξοπλισμό και χώρο."),
                         ("Skimmer ή υπερχείλιση;", "Το skimmer είναι απλούστερο και φθηνότερο στη λειτουργία. Η υπερχείλιση δίνει νερό στο ύψος του δαπέδου και όψη καθρέφτη."),
                         ("Τι χρώμα liner να διαλέξω;", "Λευκό για τιρκουάζ νερό, άμμου για φυσικό, γκρι ή ανθρακί για βαθύ μπλε. Φέρνουμε δείγματα στον χώρο σας."),
                         ("Αδειάζουμε την πισίνα τον χειμώνα;", "Όχι. Η πισίνα με liner μένει γεμάτη. Χαμηλώνουμε λίγο τη στάθμη αν υπάρχει παγετός και βάζουμε κάλυμμα."),
                         ("Πόση συντήρηση θέλει;", "Περίπου μισή ώρα την εβδομάδα: μετρήσεις pH και χλωρίου, καλάθια skimmer, σκούπισμα, πλύση φίλτρου."),
                         ("Φτιάχνετε πισίνες σε νησιά;", "Ναι. Έχουμε έργα σε Λήμνο, Μύκονο, Ρόδο, Κέρκυρα και Σαλαμίνα."),
                         ("Αλλάζετε liner σε παλιά πισίνα;", "Ναι, και σε πισίνες άλλων κατασκευαστών, αφού δούμε σκελετό και προφίλ."),
                         ("Μιλάτε αγγλικά;", "Ναι. Πολλοί πελάτες μας ζουν στο εξωτερικό και τα λέμε στα αγγλικά, στο τηλέφωνο ή στο WhatsApp.")],
                    rel=["prokat", "permit", "cost", "maint"])
    P["contact"] = dict(slug="epikoinonia", short="Επικοινωνία", hero="pisina-prokat-deck-xaplostres-thea", body=_contact,
                        title="Επικοινωνία | Pisina Prokat - Spartakos, πισίνες προκάτ, Καλλιθέα",
                        desc="Επικοινωνήστε για πισίνα προκάτ: +30 212 104 8320, WhatsApp και Viber +30 693 650 5824, pisina.gr@gmail.com. Ξενοφώντος 112, Καλλιθέα.",
                        h1="Επικοινωνία")
    P["privacy"] = dict(slug="aporrito", short="Απόρρητο", hero="tirkouaz-nero-leuko-liner", body=_privacy, noindex=True, no_form=True,
                        title="Απόρρητο και χρήση φωτογραφιών | Pisina Prokat - Spartakos",
                        desc="Πώς χειριζόμαστε τα στοιχεία που στέλνετε με τη φόρμα και ποιοι όροι ισχύουν για τη χρήση των φωτογραφιών του ιστότοπου.",
                        h1="Απόρρητο")
    return P
