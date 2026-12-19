"""Faithful FR→EN and EN→nb (bokmål) copy replacements for bundled templates."""

from __future__ import annotations

# Strings flagged for native-speaker review (appended in agent report).
UNCERTAIN_STRINGS: list[str] = []

CHERCHE_FR_EN: list[tuple[str, str]] = [
    ("Cherche en Corps FR", "Cherche en Corps"),
    ("CRÉATION · UN DUO DE OUILI NANA & RAPHAËL SAINT-LAURENT", "CREATION · A DUO BY OUILI NANA & RAPHAËL SAINT-LAURENT"),
    ("CRÉATION · UN DUO DE OUILI NANA &amp; RAPHAËL SAINT-LAURENT", "CREATION · A DUO BY OUILI NANA &amp; RAPHAËL SAINT-LAURENT"),
    ("· 2 interprètes", "· 2 performers"),
    ("scène & plein air", "stage & open air"),
    ("scène &amp; plein air", "stage & open air"),
    ("La quête de sens et de joie dans un monde en mouvement.", "A search for meaning in a world in motion."),
    ("Une quête de sens dans un monde en mouvement.", "A search for meaning in a world in motion."),
    (
        "Que cherchons-nous ? Le bonheur ? De meilleures conditions de vie ? Un mode de vie plus respectueux de notre environnement ? Il est difficile, de prime abord, de prendre conscience de ce que nous recherchons réellement. En dansant, nous explorons et exposons cette réflexion pour nous et pour nos spectateurs. Cette recherche imprécise et constante est donc le thème de Cherche en Corps. »",
        "What are we looking for? Happiness? Better living conditions? A way of life that treats our environment with more care? It is hard, at first, to grasp what we are really searching for. Through dance, we explore and lay bare that question, for ourselves and for our audience. That imprecise, constant search is the subject of Cherche en Corps.”",
    ),
    (
        "Le titre joue sur « chercher avec le corps » et l'écho d'un « encore » : l'exploration et l'éternel retour. À travers une série de tableaux liés, les danseurs passent de la tension au relâchement, de la connexion à la solitude, de la fragilité à la résilience.",
        "The title plays on “searching with the body” and the echo of “encore” — exploration and eternal return. Through a series of linked tableaux, the dancers move from tension to release, from connection to solitude, from fragility to resilience.",
    ),
    (
        "Attraction-Répulsion ; Similarité-Différentialité ; Connu-Inconnu ; Contradiction-Concordance. C'est avec ces tensions que Ouili et Raphaël jouent, et qu'ils se créent leur façon d'appréhender corporellement les situations. Ce sont ces jeux, et parfois ces résultats, que « Cherche en Corps » montre au public.",
        "Attraction-Repulsion; Similarity-Difference; Known-Unknown; Contradiction-Concordance. These are the tensions Ouili and Raphaël play with, and through which they build their own bodily way of meeting a situation. It is that play, and sometimes its results, that “Cherche en Corps” shows the audience.",
    ),
    (
        "Attraction-Répulsion ; Similarité-Différence ; Connu-Inconnu ; Contradiction-Concordance. C'est avec ces tensions que Ouili et Raphaël jouent, et qu'ils créent leur façon d'appréhender corporellement les situations. Ce sont ces jeux, et parfois ces résultats, que « Cherche en Corps » montre au public.",
        "Attraction-Repulsion; Similarity-Difference; Known-Unknown; Contradiction-Concordance. These are the tensions Ouili and Raphaël play with, and through which they build their own bodily way of meeting a situation. It is that play, and sometimes its results, that “Cherche en Corps” shows the audience.",
    ),
    (
        "Au fond, la pièce demande comment coexister malgré nos différences, et comment les quêtes individuelles s'accordent à un rythme collectif. Elle embrasse l'incertitude et invite à trouver du sens non dans des réponses figées, mais dans le geste partagé — ensemble et séparément.",
        "At its core, the piece asks how to coexist despite our differences, and how individual quests align with a collective rhythm. It embraces uncertainty and invites us to find meaning not in fixed answers, but in the shared gesture, together and apart.",
    ),
    (
        "Au fond, la pièce demande comment coexister malgré nos différences, et comment les quêtes individuelles s'accordent à un rythme collectif. Elle accueille l'incertitude et invite à trouver du sens non dans des réponses figées, mais dans le geste partagé, ensemble et séparément.",
        "At its core, the piece asks how to coexist despite our differences, and how individual quests align with a collective rhythm. It embraces uncertainty and invites us to find meaning not in fixed answers, but in the shared gesture, together and apart.",
    ),
    ("Distribution", "Credits"),
    ("Vidéos", "Videos"),
    ("TEASER", "TEASER"),
    ("RÉFÉRENCE · SAN FRANCISCO", "REFERENCE · SAN FRANCISCO"),
    ("plus de vidéos sur la chaîne ↗", "more on our YouTube channel ↗"),
    ("durée ·", "duration ·"),
    ("chorégraphie · interprétation", "choreography · performance"),
    ("dossier de diffusion ↓", "download dossier ↓"),
    ("Les interprètes", "The performers"),
    ("Tarifs", "Performance fees"),
    ("Réserver Cherche en Corps ?", "Book Cherche en Corps?"),
    ("adaptable — plateau, festival, plein air", "adaptable: stage, festival, open air"),
    (
        "Compagnie binationale — un chorégraphe-interprète à Oslo, l'autre à Paris. Une collaboration franco-norvégienne où le hip-hop dialogue avec la danse contemporaine.",
        "A binational company: one choreographer-performer in Oslo, the other in Paris. A Franco-Norwegian collaboration where hip-hop meets contemporary dance.",
    ),
    ("Une seule représentation", "Single performance"),
    ("Deux représentations", "Two performances"),
    ("Trois représentations", "Three performances"),
    ("Une présentation pour un public ciblé.", "One presentation for a targeted audience."),
    ("Portée élargie, 250 € économisés par représentation.", "Expanded reach, €250 saved per show."),
    ("Meilleur rapport qualité-prix — 1 500 € d'économies au total.", "Best value — €1,500 total savings."),
    (
        "Tarifs indicatifs pour la version d'une heure. Versions 30 minutes et 10 minutes disponibles — contactez-nous. Ateliers et rencontres en complément : voir la page",
        "Indicative rates for the 1-hour version. 30-minute and 10-minute versions available — contact us. Workshops and talks as add-ons: see the",
    ),
    ("pack de tournée ↓", "touring pack ↓"),
    ("nous écrire →", "get in touch →"),
    (
        "bboy formé au Black Blanc Beur et Yeah Yellow, fondateur de THT. Il a dansé des États-Unis à l'Égypte.",
        "bboy trained with Black Blanc Beur and Yeah Yellow, founder of THT. He has performed from the US to Egypt.",
    ),
    (
        "bboy nourri par la danse contemporaine et une pratique somatique, il interroge la tradition par une recherche esthétique et philosophique du corps.",
        "a bboy shaped by contemporary dance and somatic practice, questioning tradition through an aesthetic and philosophical inquiry of the body.",
    ),
]

# Native French polish (FR bundles only; agenda rows protected via apply_fr_native_copy).
FR_NATIVE_PAIRS: list[tuple[str, str]] = [
    # index.html (newsletter subtitle; injected block uses newsletter_block() spacing)
    (
        "Dates, créations, battles: quelques mails par saison.",
        "Dates, créations, battles : quelques mails par saison.",
    ),
    # index.html
    (
        "Trois pièces au répertoire, du solo au trio — pensées pour les grands plateaux comme pour le plein air.",
        "Trois pièces au répertoire, du solo au trio, pensées pour les grands plateaux comme pour le plein air.",
    ),
    (
        "Initiation tous âges — hip-hop freestyle, bboying, house, popping — et atelier avancé de bboying : style, musicalité, technique.",
        "Initiation pour tous les âges : hip-hop freestyle, bboying, house, popping ; et atelier avancé de bboying (style, musicalité, technique).",
    ),
    (
        "Battles, spectacles chorégraphiés, photo &amp; vidéo — une équipe éclectique au service de la culture hip-hop.",
        "Battles, spectacles chorégraphiés, photo et vidéo : une équipe éclectique au service de la culture hip-hop.",
    ),
    ("Atelier avancé de bboying —", "Atelier avancé de bboying :"),
    ("Ateliers d'initiation —", "Ateliers d'initiation :"),
    ("▶ FLEUR — bande-annonce", "▶ FLEUR, bande-annonce"),
    ("▶ Cherche en Corps — teaser", "▶ Cherche en Corps, teaser"),
    ('title="WINDOWS — teaser"', 'title="WINDOWS, teaser"'),
    # cherche-en-corps.html
    (
        "La quête de sens et de joie dans un monde en mouvement.",
        "Une quête de sens dans un monde en mouvement.",
    ),
    (
        "Le titre joue sur « chercher avec le corps » et l'écho d'un « encore » — l'exploration et l'éternel retour. À travers une série de tableaux liés, les danseurs passent de la tension au relâchement, de la connexion à la solitude, de la fragilité à la résilience.",
        "Le titre joue sur « chercher avec le corps » et l'écho d'un « encore » : l'exploration et l'éternel retour. À travers une série de tableaux liés, les danseurs passent de la tension au relâchement, de la connexion à la solitude, de la fragilité à la résilience.",
    ),
    ("adaptable — plateau, festival, plein air", "adaptable : plateau, festival, plein air"),
    (
        "Compagnie binationale — un chorégraphe-interprète à Oslo, l'autre à Paris. Une collaboration franco-norvégienne où le hip-hop dialogue avec la danse contemporaine.",
        "Compagnie binationale : un chorégraphe-interprète à Oslo, l'autre à Paris. Collaboration franco-norvégienne où le hip-hop dialogue avec la danse contemporaine.",
    ),
    ("Meilleur tarif — 1 500 € d'économie au total.", "Meilleur tarif : 1 500 € d'économie au total."),
    (
        "Tarifs indicatifs pour la version longue. Versions 30 min et 10 min disponibles — nous contacter. Ateliers et rencontres en complément : voir la page",
        "Tarifs indicatifs pour la version longue. Versions 30 min et 10 min disponibles : contactez-nous. Ateliers et rencontres en complément : voir la page",
    ),
    ("Centre de la danse Pierre Doussaint — GPSEO · Eina Dance (RED), Norvège", "Centre de la danse Pierre Doussaint, GPSEO · Eina Dance (RED), Norvège"),
    ("Palace of Fine Arts — San Francisco", "Palace of Fine Arts, San Francisco"),
    ("Centre culturel Bruegel — Bruxelles", "Centre culturel Bruegel, Bruxelles"),
    ("Carrières-sous-Poissy — Yvelines", "Carrières-sous-Poissy, Yvelines"),
    ("Oslo, Norvège — mars 2022", "Oslo, Norvège, mars 2022"),
    ("Montpellier — juillet 2023", "Montpellier, juillet 2023"),
    ("Eina Dance (RED) — Norvège", "Eina Dance (RED), Norvège"),
    ("Sélection Festival Détours — Bruxelles, 2022", "Sélection Festival Détours, Bruxelles, 2022"),
    ("Sélection San Francisco International Hip Hop Dance Festival — 2022", "Sélection San Francisco International Hip Hop Dance Festival, 2022"),
    ('alt="GPSEO — Centre de la danse Pierre Doussaint"', 'alt="GPSEO, Centre de la danse Pierre Doussaint"'),
    ('title="GPSEO — Centre de la danse Pierre Doussaint"', 'title="GPSEO, Centre de la danse Pierre Doussaint"'),
    ('alt="Centre de la danse Pierre Doussaint — GPSEO"', 'alt="Centre de la danse Pierre Doussaint, GPSEO"'),
    ("WINDOWS — sur demande", "WINDOWS, sur demande"),
    ("Elle embrasse l'incertitude", "Elle accueille l'incertitude"),
    ("Similarité-Différentialité", "Similarité-Différence"),
    ("qu'ils se créent leur façon d'appréhender", "qu'ils créent leur façon d'appréhender"),
    ("surprendre son audience", "surprendre le public"),
    ("Une présentation pour un public ciblé.", "Pour une date isolée."),
    # ateliers.html
    (
        "Prolongez le spectacle par des activités qui approfondissent l'engagement, ouvrent la discussion et relient l'œuvre à votre public. Chaque proposition renforce l'expérience artistique et professionnelle.",
        "Prolongez le spectacle par des temps de pratique et d'échange qui créent un lien direct entre l'œuvre et votre public.",
    ),
    (
        "Les réservations multiples ouvrent droit à une réduction sur le tarif combiné.",
        "Un tarif dégressif s'applique dès deux activités combinées.",
    ),
    (
        "Les activités se combinent pour composer un programme complet — associer un atelier à une rencontre artistique, ou imaginer un week-end entier de représentations et d'échanges. Les réservations multiples ouvrent droit à",
        "Les activités se combinent pour composer un programme complet : associer un atelier à une rencontre artistique, ou imaginer un week-end entier de représentations et d'échanges. Les réservations multiples ouvrent droit à",
    ),
    (
        "Contenu, durée et progression s'adaptent à votre public, votre lieu et vos objectifs. Dites-nous ce que vous imaginez — nous construisons le format avec vous.",
        "Contenu, durée et progression s'adaptent à votre public, votre lieu et vos objectifs. Dites-nous ce que vous imaginez : nous construisons le format avec vous.",
    ),
    # contact.html
    (
        "Programmation d'un spectacle, organisation d'un atelier, battle, projet photo ou vidéo — écrivez-nous, on répond vite.",
        "Pour programmer un spectacle, organiser un atelier, un battle ou un projet photo ou vidéo, écrivez-nous : nous répondons rapidement.",
    ),
    ("Carrières-sous-Poissy — Île-de-France", "Carrières-sous-Poissy, Île-de-France"),
    (
        "Votre message est bien parti. On revient vers vous au plus vite — en attendant, les teasers sont sur notre chaîne YouTube.",
        "Votre message a bien été envoyé. Nous revenons vers vous très vite. En attendant, retrouvez nos teasers sur la chaîne YouTube.",
    ),
    # fleur.html (venues / awards)
    (
        "Le SAX · Château Éphémère · Café Danses · La Scène du Loing · Le Chaplin — Mantes-la-Jolie · GPSEO via le Centre de la danse Pierre Doussaint",
        "Le SAX · Château Éphémère · Café Danses · La Scène du Loing · Le Chaplin, Mantes-la-Jolie · GPSEO via le Centre de la danse Pierre Doussaint",
    ),
    ("Theater Without Funds — meilleure création chorégraphique", "Theater Without Funds, meilleure création chorégraphique"),
    ("Concours national de la danse étudiante — mention spéciale", "Concours national de la danse étudiante, mention spéciale"),
    ("Château Éphémère — Carrières-sous-Poissy", "Château Éphémère, Carrières-sous-Poissy"),
    ("Café Danses Bobby Sands — Savigny-le-Temple", "Café Danses Bobby Sands, Savigny-le-Temple"),
    ("La Scène du Loing — Nemours", "La Scène du Loing, Nemours"),
    ("Le Chaplin — Mantes-la-Jolie", "Le Chaplin, Mantes-la-Jolie"),
    ("CDLD Pierre Doussaint — Les Mureaux", "CDLD Pierre Doussaint, Les Mureaux"),
    ("Institut Français du Togo — Lomé", "Institut Français du Togo, Lomé"),
    ("Bibliothèque d'Alexandrie — Égypte", "Bibliothèque d'Alexandrie, Égypte"),
    ("Festival Groov On — Mantes-la-Jolie", "Festival Groov On, Mantes-la-Jolie"),
    ("1re place Campeonato navarro de Hip-Hop (Tudela — 2018)", "1re place Campeonato navarro de Hip-Hop (Tudela, 2018)"),
    ("3e place battle WIBA (Manchester — 2019)", "3e place battle WIBA (Manchester, 2019)"),
    ("Finaliste Legits Blast 7 To Drink (Prague — 2020)", "Finaliste Legits Blast 7 To Drink (Prague, 2020)"),
    ("Finaliste 7 to Smoke Nordic Breakleague (Copenhague — 2021)", "Finaliste 7 to Smoke Nordic Breakleague (Copenhague, 2021)"),
    ("Top 8 Floor is Flava International (Bruxelles — 2020)", "Top 8 Floor is Flava International (Bruxelles, 2020)"),
    ("Top 8 battle Doyobe International (Salzbourg — 2015)", "Top 8 battle Doyobe International (Salzbourg, 2015)"),
    ("Top 8 World Breaking Classics (Eindhoven — 2025)", "Top 8 World Breaking Classics (Eindhoven, 2025)"),
    ("Top 8 Crew Legend World Final (Évry — 2025)", "Top 8 Crew Legend World Final (Évry, 2025)"),
    ("Top 4 UK Bboy Championship (Manchester — 2026)", "Top 4 UK Bboy Championship (Manchester, 2026)"),
    (
        "reste éphémère et fragile — face à la négligence, ou face à son écosystème.",
        "reste éphémère et fragile, face à la négligence ou face à son écosystème.",
    ),
    ('title="FLEUR — extrait"', 'title="FLEUR, extrait"'),
    ('title="FLEUR — bande-annonce"', 'title="FLEUR, bande-annonce"'),
    ('alt="FLEUR — affiche"', 'alt="FLEUR, affiche"'),
    ("JAY — LeDockerNoir", "JAY, LeDockerNoir"),
    ("Le SAX — Achères", "Le SAX, Achères"),
    ("La Place — Paris", "La Place, Paris"),
    ("MPAA Broussais — Paris", "MPAA Broussais, Paris"),
    ('alt="FLEUR — Ouili Nana"', 'alt="FLEUR, Ouili Nana"'),
    ('alt="FLEUR — LeDockerNoir"', 'alt="FLEUR, LeDockerNoir"'),
    ('alt="WINDOWS — noir plateau"', 'alt="WINDOWS, noir de scène"'),
    # windows.html
    (
        "Centre de la danse Pierre Doussaint — GPSEO · Château Éphémère, Carrières-sous-Poissy",
        "Centre de la danse Pierre Doussaint, GPSEO · Château Éphémère, Carrières-sous-Poissy",
    ),
    (
        "La lumière est ce qui se montre. Les leds que les danseurs portent dessinent des fenêtres : elles désignent ce qui est visible, ce que l'on choisit de rendre visible — pas nécessairement ce qui existe.",
        "La lumière est ce qui se montre. Les leds que les danseurs portent dessinent des fenêtres : elles désignent ce qui est visible, ce que l'on choisit de rendre visible, pas nécessairement ce qui existe.",
    ),
    ("Ouverture du festival GROOV'On — Les Mureaux, 2024", "Ouverture du festival GROOV'On, Les Mureaux, 2024"),
    ("Sélection concours national Les Synodales — Sens, 2025", "Sélection concours national Les Synodales, Sens, 2025"),
    ("Sélection concours chorégraphique Next Urban Legend — Sevran, 2025", "Sélection concours chorégraphique Next Urban Legend, Sevran, 2025"),
    (
        "La création lumière est intégrée à la chorégraphie à l'aide de leds lumineuses. Le spectacle se joue sous un noir plateau du début à la fin, les danseurs portant les projecteurs directement sur eux.",
        "La création lumière est intégrée à la chorégraphie à l'aide de leds. Le spectacle se joue en noir de scène, du début à la fin, les danseurs portant les projecteurs sur eux.",
    ),
    (
        "La musique électronique de Ouili Nana donne une atmosphère à la fois rétro et futuriste, pour rendre un aspect intemporel à l'esthétique.",
        "La musique électronique de Ouili Nana donne une atmosphère à la fois rétro et futuriste et confère à l'esthétique un caractère intemporel.",
    ),
    (
        "Les images subtiles de la scénographie sont ainsi contrastées avec les codes et l'énergie performative des danseurs.",
        "Les images subtiles de la scénographie contrastent ainsi avec les codes et l'énergie des danseurs.",
    ),
]

# WINDOWS creation year in bundle copy (not performance dates such as GROOV'On 2024).
WINDOWS_CREATION_YEAR_PAIRS: list[tuple[str, str]] = [
    ("Création 2024 · chorégraphie Ouili Nana", "Création 2025 · chorégraphie Ouili Nana"),
    ("A 2024 creation · choreography by Ouili Nana", "A 2025 creation · choreography by Ouili Nana"),
    ("2024 creation · choreography by Ouili Nana", "2025 creation · choreography by Ouili Nana"),
    (">création 2024</span>", ">création 2025</span>"),
    (">création</span> · 2024</span>", ">création</span> · 2025</span>"),
    (">2024 creation</span>", ">2025 creation</span>"),
    ("text-transform:uppercase\">création 2024</span>", "text-transform:uppercase\">création 2025</span>"),
    ("Verk fra 2024", "Verk fra 2025"),
    ("Skapelse 2024", "Skapelse 2025"),
]

# Homepage EN block and shared EN UI (applied when lang is nb after EN block is selected).
SITE_EN_NO: list[tuple[str, str]] = [
    ("COMPAGNIE THT", "THT company"),
    ("compagnie tht", "THT company"),
    ("THT Company", "THT company"),
    ("workshops", "verksteder"),
    ("WORKS · WORKSHOPS · EVENTS", "VERK · VERKSTEDER · ARRANGEMENTER"),
    ("Move the gaze.", "Bevege blikket."),
    ("Question our certainties.", "Utfordre det vi tar for gitt."),
    (
        "Far from preconceived images, THT presents hip-hop and bboying for what they truly are: dance.",
        "Langt fra forutinntatte bilder viser THT hip-hop og bboying for det de virkelig er: dans.",
    ),
    ("discover the works ↓", "utforsk verkene ↓"),
    (
        "Three works in repertoire, solo to trio — built for main stages and open-air events alike.",
        "Tre verk i repertoaret, solo til trio: laget for både hovedscener og utendørs arrangementer.",
    ),
    (
        "Beginner workshops for all ages — hip-hop freestyle, bboying, house, popping — and an advanced bboying lab: style, musicality, technique.",
        "Nybegynnerverksteder for alle aldre: hip-hop freestyle, bboying, house, popping, og et avansert bboying-lab: stil, musikalitet, teknikk.",
    ),
    (
        "Battles, choreographed shows, photo & video — an eclectic team celebrating hip-hop culture.",
        "Battles, koreograferte forestillinger, foto og video: et eklektisk team som feirer hip-hop-kulturen.",
    ),
    ("REPERTOIRE 26–27 · AVAILABLE FOR TOURING", "REPERTOAR 26–27 · TILGJENGELIG FOR TURNÉ"),
    ("solo · 55 min · Ouili Nana", "solo · 55 min · Ouili Nana"),
    ("duet · 50 min · Nana / Saint-Laurent", "duo · 50 min · Nana / Saint-Laurent"),
    ("trio · 20 min · premiered 2025", "trio · 20 min · premiered 2025"),
    ("12 March 2027", "12. mars 2027"),
    (
        "Advanced bboying lab —",
        "Avansert bboying-lab:",
    ),
    (
        "every dancer is pushed to find their own voice: originality, personal expression, musicality, technique.",
        "hver danser oppfordres til å finne sin egen stemme: originalitet, personlig uttrykk, musikalitet, teknikk.",
    ),
    ("Beginner workshops —", "Nybegynnerverksteder:"),
    (
        "first steps into urban dance: hip-hop freestyle, bboying, house dance, popping. All ages.",
        "første steg inn i urban dance: hip-hop freestyle, bboying, house dance, popping. Alle aldre.",
    ),
    ("book a workshop →", "bestill verksted →"),
    ("artistic direction · choreography · performance", "kunstnerisk ledelse · koreografi · dans"),
    (
        "Trained with Black Blanc Beur and Yeah Yellow, a bboy first, he performed from the US to Egypt before founding THT. First prize for choreography at the Theater Without Funds festival (Alexandria).",
        "Utdannet ved Black Blanc Beur og Yeah Yellow, bboy først, han har danset fra USA til Egypt før han grunnla THT. Førstepris for koreografi ved Theater Without Funds-festivalen (Alexandria).",
    ),
    (
        "A bboy shaped by contemporary dance and somatic practice, he questions tradition through an aesthetic and philosophical inquiry of the body.",
        "En bboy formet av samtidsdans og somatisk praksis, han undersøker tradisjon gjennom en estetisk og filosofisk utforskning av kroppen.",
    ),
    ("lighting design · scenography", "lysdesign · scenografi"),
    (
        "Together with Tony Cordella and Tessa Raguel (performers, WINDOWS), he completes a team where light is part of the choreography.",
        "Sammen med Tony Cordella og Tessa Raguel (dansere, WINDOWS) fullender han et team der lyset er en del av koreografien.",
    ),
    ("youtube channel ↗", "YouTube-kanal ↗"),
    ("▶ FLEUR — trailer", "▶ FLEUR — trailer"),
    ("▶ Cherche en Corps — teaser", "▶ Cherche en Corps — teaser"),
    ("Stay in the loop", "Hold deg oppdatert"),
    ("Tour dates, new work, a few emails per season.", "Turnédatoer, nytt verk, noen få e-poster per sesong."),
    ("Email address *", "E-postadresse *"),
    ("City (optional)", "By (valgfritt)"),
    ("Organisation (optional)", "Organisasjon (valgfritt)"),
    (
        "I agree that my details (name, email, city, organisation) may be stored to send me THT Company news. I can withdraw consent anytime at compagnie.tht@gmail.com (GDPR).",
        "Jeg samtykker i at opplysningene mine (navn, e-post, by, organisasjon) kan lagres for å sende meg nyheter fra THT company. Jeg kan når som helst trekke samtykket tilbake på compagnie.tht@gmail.com (GDPR).",
    ),
    ("booking →", "booking →"),
    # Fleur EN → NO
    ("A WORK BY OUILI NANA", "ET VERK AV OUILI NANA"),
    (
        "A spellbinding journey where grace meets raw performance.",
        "En fengslende reise der ynde møter rå uttrykksevne.",
    ),
    (
        "Inseparable from the time it dances with, beauty endlessly veils and unveils itself. FLEUR tells this story through the language of the body and hip-hop dance. Like a flower feeding on its environment, beauty draws on our desires and our subjectivity, building a path where its movements open — until it fully blooms. Yet the flower, like beauty, so perfect in our eyes, remains ephemeral and fragile — to neglect, and to its own ecosystem.",
        "Uatskillelig fra tiden den danser med, skjuler og avslører skjønnheten seg i det uendelige. FLEUR forteller denne historien gjennom kroppens språk og hip-hop-dans. Som en blomst som henter næring fra omgivelsene, henter skjønnheten fra våre ønsker og vår subjektivitet, og åpner en vei der bevegelsene blomstrer. Blomsten, som skjønnheten, kan virke fullkommen, men er flyktig og skjør, overfor forsømmelse og sitt eget økosystem.",
    ),
    (
        "FLEUR presents the initiatory journey of a dancer through his [REDACTED] and his discovery of his environment, using the metaphor of a flower. Through gesture and dance, this metaphor illustrates the notion of grace and beauty, as well as the constant interaction between our individuality and our environment.",
        "FLEUR skildrer en dansers initiasjonsreise og oppdagelsen av omgivelsene, med blomsten som metafor. Gjennom gest og dans viser metaforen ynde og skjønnhet, og samspillet mellom vår individualitet og omgivelsene.",
    ),
    (
        "Born into a family of artists, Ouili discovered hip-hop dance in 2011 in Carrières-sous-Poissy. Trained with Black Blanc Beur and Yeah Yellow, a floor-focused bboy who also moves standing, he performed from the US to Egypt before turning to choreography. In Alexandria, at the Theater Without Funds festival, the first draft of FLEUR won him his first prize.",
        "Født i en kunstnerfamilie oppdaget Ouili hip-hop-dans i 2011 i Carrières-sous-Poissy. Utdannet ved Black Blanc Beur og Yeah Yellow, en bboy med fokus på gulvet som også beveger seg stående, han danset fra USA til Egypt før han vendte seg mot koreografi. I Alexandria, ved Theater Without Funds-festivalen, ga første utkast av FLEUR ham hans første pris.",
    ),
    ("direction · performance · lighting · music composition", "regi · dans · lys · musikkomposisjon"),
    ("CHOREOGRAPHIC INTENT", "KOREOGRAFISK INTENSJON"),
    (
        "FLEUR is meant to be an accessible show. Its narrative, though very abstract, is built on strong, striking images, like moving photographs, to guide the audience and immerse them in the world the show proposes.",
        "FLEUR er ment som en tilgjengelig forestilling. Fortellingen, selv om den er svært abstrakt, bygger på sterke, slående bilder, som bevegelige fotografier, for å lede publikum og dyppe dem inn i forestillingens univers.",
    ),
    (
        "The interpreter’s versatility takes the audience into completely different worlds. The show, centred mainly on bboying, draws on house dance, waacking, freestyle hip-hop and animation.",
        "Utøverens allsidighet tar publikum med til helt ulike verdener. Forestillingen, med bboying i sentrum, trekker på house dance, waacking, freestyle hip-hop og animation.",
    ),
    ("Theater Without Funds — best choreographic work", "Theater Without Funds — beste koreografiske verk"),
    ("National student dance competition — special mention", "Nasjonal studentdansekonkurranse — spesialomtale"),
    ('Finalist, "Balance ton talent"', 'Finalist, «Balance ton talent»'),
    ("SELECTED PERFORMANCES", "UTVALGTE FRAMFØRINGER"),
    ("▶ Lighting design at Le SAX", "▶ Lysdesign ved Le SAX"),
    ("▶ Photo session with LeDockerNoir", "▶ Fotosesjon med LeDockerNoir"),
    # Windows
    ("PREMIERED 2025 · CHOREOGRAPHY OUILI NANA", "PREMIERE 2025 · KOREOGRAFI OUILI NANA"),
    ("What if light didn't reveal — but confined?", "Hva om lyset ikke avslørte, men innesluttet?"),
    (
        "Inspired by Plato's allegory of the cave, WINDOWS places three dancers in windows of light cut out of the black stage. Each moves within their frame, prisoner of what they believe they see — until the windows shift, cross, and open. François Kaleka's",
        "Inspirert av Platons hulelignelse plasserer WINDOWS tre dansere i lysvinduer skåret ut av den svarte scenen. Hver beveger seg i sin ramme, fange av det de tror de ser, til vinduene forskyves, krysses og åpnes. François Kalekas",
    ),
    ("lighting · scenography", "lys · scenografi"),
    (
        "Our screens have become our windows: frames of light that claim to show the world and end up replacing it. WINDOWS brings that tension to the stage — three bodies, three frames, and the question of what we choose to look at.",
        "Skjermene våre er blitt vinduene våre: lysrammer som skal vise verden og ender med å erstatte den. WINDOWS bringer denne spenningen til scenen: tre kropper, tre rammer, og spørsmålet om hva vi velger å se på.",
    ),
    # Ateliers
    ("TEACHING · AROUND CHERCHE EN CORPS · ALL LEVELS", "UNDERVISNING · RUNDT CHERCHE EN CORPS · ALLE NIVÅ"),
    (
        "Complement the performance with activities that deepen engagement, encourage discussion, and connect the work with your community. Each offering strengthens the artistic and professional experience.",
        "Suppler forestillingen med aktiviteter som utdyper engasjement, åpner for samtale og knytter verket til publikum. Hvert tilbud styrker den kunstneriske og profesjonelle opplevelsen.",
    ),
    ("Talks & foundations", "Samtaler og grunnlag"),
    ("SHORT FORMATS · INDICATIVE FEES", "KORTE FORMAT · VEILEDENDE PRISER"),
    (
        "A conversation about our creative process and the making of Cherche en Corps.",
        "En samtale om vår skapende prosess og arbeidet med Cherche en Corps.",
    ),
    (
        "A live look at the choreographic process as the work takes shape.",
        "Et direkte innblikk i den koreografiske prosessen mens verket tar form.",
    ),
    ("B-boying foundations", "B-boying-grunnlag"),
    (
        "An introduction to floorwork, freezes, and improvisation rooted in hip-hop basics.",
        "En innføring i gulvarbeid, freezes og improvasjon med rot i hip-hop-grunnlaget.",
    ),
    ("MASTERCLASSES · HALF-DAY", "MASTERCLASSER · HALV DAG"),
    ("Dynamic storytelling", "Dynamisk fortelling"),
    (
        "A masterclass on turning emotion into movement and confident stage presence.",
        "En masterclass i å gjøre følelser til bevegelse og trygg tilstedeværelse på scenen.",
    ),
    (
        "A workshop exploring individuality, connection, and collective creation.",
        "Et verksted som utforsker individualitet, tilknytning og kollektiv skapelse.",
    ),
    (
        "A cross-disciplinary session blending hip-hop vocabulary with contemporary spatial and compositional tools.",
        "En tverrfaglig økt som blander hip-hop-vokabular med samtidige romlige og kompositoriske verktøy.",
    ),
    (
        "Activities can be combined to create a comprehensive program — pairing a workshop with an artist talk, or planning a full weekend of performances and engagement. Multiple bookings earn a reduction on the combined fee.",
        "Aktivitetene kan kombineres til et helhetlig program: verksted sammen med kunstnersamtale, eller en hel helg med forestillinger og møter. Flere bestillinger gir reduksjon på samlet pris.",
    ),
    ("reduction on combined fee", "reduksjon på samlet pris"),
    (
        "Content, length and progression adapt to your audience, your venue and your goals. Tell us what you have in mind — we build the format with you.",
        "Innhold, lengde og progresjon tilpasses publikum, sted og mål. Fortell hva du ønsker, så bygger vi formatet sammen med deg.",
    ),
    # Contact
    (
        "Booking a show, planning a workshop, a battle, a photo or video project — write to us, we answer fast.",
        "Booking av forestilling, verksted, battle, foto- eller videoprosjekt: skriv til oss, vi svarer raskt.",
    ),
    ("Carrières-sous-Poissy — Paris region, FR", "Carrières-sous-Poissy — Paris-regionen, FR"),
    ("WINDOWS — on request", "WINDOWS — på forespørsel"),
    ('placeholder="name"', 'placeholder="navn"'),
    ("venue / organization (optional)", "spillested / organisasjon (valgfritt)"),
    ("send →", "send →"),
    ("sending…", "sender …"),
    (
        "Your message has been sent. We will get back to you soon — in the meantime, teasers are on our YouTube channel.",
        "Meldingen din er sendt. Vi svarer så snart vi kan. I mellomtiden finner du teasere på YouTube-kanalen vår.",
    ),
    (
        "Your message is on its way. We'll get back to you shortly — meanwhile, the teasers are on our YouTube channel.",
        "Meldingen din er på vei. Vi svarer så snart vi kan. I mellomtiden finner du teasere på YouTube-kanalen vår.",
    ),
    (
        "Ouili Nana is also a dancer experienced in competitions and battles in France and abroad.",
        "Ouili Nana er også en danser med erfaring fra konkurranser og battles i Frankrike og utlandet.",
    ),
    ("Breaking the frame", "Bryte rammen"),
]

# Ouili EN bundles (en/ and no/ cherche) ship English inline; normalize before nb.
CHERCHE_OUILI_EN_UPDATES: list[tuple[str, str]] = [
    ("The search for meaning and joy in a world in motion.", "A search for meaning in a world in motion."),
    ("A search for meaning and joy in a world in motion.", "A search for meaning in a world in motion."),
]

CHERCHE_EN_NO: list[tuple[str, str]] = [
    ("CREATION · A DUO BY OUILI NANA & RAPHAËL SAINT-LAURENT", "SKAPE · EN DUO AV OUILI NANA OG RAPHAËL SAINT-LAURENT"),
    ("CREATION · A DUO BY OUILI NANA &amp; RAPHAËL SAINT-LAURENT", "SKAPE · EN DUO AV OUILI NANA OG RAPHAËL SAINT-LAURENT"),
    ("· 2 performers", "· 2 utøvere"),
    ("stage & open air", "scene og utendørs"),
    ("A search for meaning in a world in motion.", "En søken etter mening i en verden i bevegelse."),
    (
        "What are we looking for? Happiness? Better living conditions? A way of life that treats our environment with more care? It is hard, at first, to grasp what we are really searching for. Through dance, we explore and lay bare that question, for ourselves and for our audience. That imprecise, constant search is the subject of Cherche en Corps.”",
        "Hva leter vi etter? Lykke? Bedre levevilkår? En livsstil som tar bedre vare på miljøet vårt? Det er vanskelig, i første omgang, å fatte hva vi egentlig søker. Gjennom dans utforsker og blottlegger vi det spørsmålet, for oss selv og for publikum. Det upresise, stadige søket er temaet i Cherche en Corps.”",
    ),
    (
        "The title plays on “searching with the body” and the echo of “encore” — exploration and eternal return. Through a series of linked tableaux, the dancers move from tension to release, from connection to solitude, from fragility to resilience.",
        "Tittelen leker med «å søke med kroppen» og ekkoet av «encore»: utforskning og evig tilbakekomst. Gjennom en serie sammenhengende tablåer beveger danserne seg fra spenning til lettelse, fra nærhet til ensomhet, fra skjørhet til motstandskraft.",
    ),
    (
        "Attraction-Repulsion; Similarity-Difference; Known-Unknown; Contradiction-Concordance. These are the tensions Ouili and Raphaël play with, and through which they build their own bodily way of meeting a situation. It is that play, and sometimes its results, that “Cherche en Corps” shows the audience.",
        "Attraksjon-Repulsjon; Likhet-Ulikhet; Kjent-Ukjent; Motsetning-Samklang. Det er spenningene Ouili og Raphaël leker med, og som de bygger sin kroppslige måte å møte en situasjon på. Det er dette spillet, og noen ganger resultatene, som «Cherche en Corps» viser publikum.",
    ),
    (
        "At its core, the piece asks how to coexist despite our differences, and how individual quests align with a collective rhythm. It embraces uncertainty and invites us to find meaning not in fixed answers, but in the shared gesture, together and apart.",
        "I kjernen spør stykket hvordan vi kan sameksistere til tross for ulikheter, og hvordan individuelle søk følger en kollektiv rytme. Det omfavner usikkerhet og inviterer til å finne mening, ikke i faste svar, men i det delte bevegelsen, sammen og hver for seg.",
    ),
    ("Credits", "Medvirkende"),
    ("Videos", "Videoer"),
    ("duration ·", "varighet ·"),
    ("choreography · performance", "koreografi · dans"),
    ("download dossier ↓", "last ned dossier ↓"),
    ("The performers", "Utøverne"),
    ("Performance fees", "Honorarer"),
    ("Book Cherche en Corps?", "Bestille Cherche en Corps?"),
    ("adaptable: stage, festival, open air", "tilpassbart: scene, festival, utendørs"),
    (
        "A binational company: one choreographer-performer in Oslo, the other in Paris. A Franco-Norwegian collaboration where hip-hop meets contemporary dance.",
        "Et binasjonalt kompani: én koreograf-utøver i Oslo, den andre i Paris. Et fransk-norsk samarbeid der hip-hop møter samtidsdans.",
    ),
    ("REFERENCE · SAN FRANCISCO", "REFERANSE · SAN FRANCISCO"),
    ("more on our YouTube channel ↗", "mer på YouTube-kanalen vår ↗"),
    ("Single performance", "Én forestilling"),
    ("Two performances", "To forestillinger"),
    ("Three performances", "Tre forestillinger"),
    ("One presentation for a targeted audience.", "Én visning for et målrettet publikum."),
    ("Expanded reach, €250 saved per show.", "Større rekkevidde, €250 spart per forestilling."),
    ("Best value — €1,500 total savings.", "Best verdi: €1 500 spart totalt."),
    (
        "Indicative rates for the 1-hour version. 30-minute and 10-minute versions available — contact us. Workshops and talks as add-ons: see the",
        "Veiledende priser for én-timesversjonen. 30- og 10-minuttersversjoner tilgjengelig. Kontakt oss. Verksteder og samtaler som tillegg: se",
    ),
    (
        "Indicative rates for the long version. 30-minute and 10-minute versions available — get in touch. Workshops and talks as add-ons: see the",
        "Veiledende priser for langversjonen. 30- og 10-minuttersversjoner tilgjengelig. Ta kontakt. Verksteder og samtaler som tillegg: se",
    ),
    ("touring pack ↓", "turnépakke ↓"),
    ("get in touch →", "ta kontakt →"),
    (
        "bboy trained with Black Blanc Beur and Yeah Yellow, founder of THT. He has performed from the US to Egypt.",
        "bboy utdannet ved Black Blanc Beur og Yeah Yellow, grunnlegger av THT. Han har danset fra USA til Egypt.",
    ),
    (
        "a bboy shaped by contemporary dance and somatic practice, questioning tradition through an aesthetic and philosophical inquiry of the body.",
        "en bboy formet av samtidsdans og somatisk praksis, som undersøker tradisjon gjennom en estetisk og filosofisk utforskning av kroppen.",
    ),
    (
        "A bboy first, Ouili is also a former athlete. He commands several dance styles — popping, waacking and house — and blends them into a style that never fails to surprise an audience. Choreographer and artistic director, founder of Compagnie THT, he holds degrees in economics (Paris I Panthéon-Sorbonne, Université de Montpellier).",
        "Bboy først og fremst er Ouili også en tidligere toppidrettsutøver. Han behersker flere dansestiler, popping, waacking og house, og blander dem til en stil som stadig overrasker publikum. Koreograf og kunstnerisk leder, grunnlegger av Compagnie THT, utdannet i økonomi (Paris I Panthéon-Sorbonne, Université de Montpellier).",
    ),
    (
        "A bboy shaped by contemporary dance and somatic education, Raphaël likes to question tradition. He offers original alternatives through an aesthetic and philosophical inquiry of the body. Trained at Vagabond Laboratoire (2013-2018), he holds an MA in Arts, “Dance &amp; performative practices” (Lille). Based in Oslo, he also teaches dance, circus and sport.",
        "Raphaël er en bboy formet av samtidsdans og somatisk arbeid, og liker å utfordre tradisjoner. Han foreslår originale alternativer gjennom en estetisk og filosofisk undersøkelse av kroppen. Utdannet ved Vagabond Laboratoire (2013-2018), han har master i kunst, «Dance &amp; performative practices» (Lille). Basert i Oslo underviser han også i dans, sirkus og idrett.",
    ),
]

WINDOWS_EN_NO: list[tuple[str, str]] = [
    (
        "Inspired by Plato's allegory of the cave, WINDOWS questions our relationship to the real in the digital age.",
        "Inspirert av Platons huleallegori utforsker WINDOWS vårt forhold til det virkelige i den digitale tidsalderen.",
    ),
    (
        "Three hip-hop dancers move through darkness, caught in a world where their perception is bounded by windows of light. Like the prisoners of the cave, at first they see only fragments of reality, reflections bent by their own windows. Carried by a driving electronic score, they break the frames and handle light as an illusion to be overcome. But will that be enough to break the chains of the cave?",
        "Tre hip-hop-dansere beveger seg i mørket, fanget i en verden der opplevelsen begrenses av lysvinduer. Som fangene i hulen ser de først bare fragmenter av virkeligheten, refleksjoner forvrengt av sine egne vinduer. Drevet av rytmisk elektronisk musikk bryter de rammer og manipulerer lyset som en illusjon de må overgå. Men blir det nok til å bryte hulens lenker?",
    ),
    (
        "Light is what shows itself. The LEDs the dancers carry draw windows: they point at what is visible, at what we choose to make visible — not necessarily at what exists.",
        "Lyset er det som viser seg. LED-lysene danserne bærer tegner vinduer: de peker på det som er synlig, det vi velger å gjøre synlig, ikke nødvendigvis det som finnes.",
    ),
    (
        "WINDOWS plays on that gap. What the beam cuts out looks like the real; what stays in the dark has not disappeared. Bodies cross these frames, move them, switch them off, and every shift reopens the same question: are we looking at the world, or only at the part of it that is lit?",
        "WINDOWS leker med det gapet. Det lyset skjærer ut ser ut som det virkelige; det som forblir i mørket har ikke forsvunnet. Kroppene krysser rammene, flytter dem, slukker dem, og hvert skift åpner det samme spørsmålet på nytt: ser vi på verden, eller bare den delen av den som er opplyst?",
    ),
    (
        "The lighting design is built into the choreography through LED units. The piece is performed in complete stage blackout from beginning to end, the dancers carrying the lights on themselves.",
        "Lysdesignet er vevd inn i koreografien via LED-enheter. Stykket spilles i full scenemørke fra start til slutt, danserne bærer lysene på kroppen.",
    ),
    (
        "Ouili Nana's electronic score gives the work an atmosphere at once retro and futuristic, lending the aesthetic a timeless quality.",
        "Ouili Nanas elektroniske musikk gir verket en atmosfære som er både retro og futuristisk, og gir estetikken et tidløst preg.",
    ),
    (
        "The dancers, specialists in bboying, speak through the codes of hip-hop. The subtle images of the set design are set against the codes and performative energy of those dancers.",
        "Danserne, spesialister i bboying, uttrykker seg gjennom hip-hopens koder. Scenografiens subtile bilder står i kontrast til kodene og den performative energien hos danserne.",
    ),
    ("Opening of the GROOV'On festival — Les Mureaux, 2024", "Åpning av festivalen GROOV'On, Les Mureaux, 2024"),
    ("The choreographer", "Koreografen"),
    (
        "Ouili Nana is a hip-hop choreographer and dancer, founder of Compagnie THT. A graduate in economics (Paris I Panthéon-Sorbonne and Université de Montpellier), he is known for award-winning choreographic work, notably “FLEUR” (first prize at the Theater Without Funds festival in Alexandria, 2019) and pieces selected by international festivals such as Détours in Brussels and the San Francisco International Hip Hop Dance Festival. As a dancer he has collected many distinctions in international battles, including third place at Battle of the Year France (2016) and finals in Prague, Copenhagen and Manchester. His technical base runs from bboying to house dance, with artistic collaborations (Compagnie Black Blanc Beur, Yeah Yellow) and international touring (Breakin’ Convention US, Sadler’s Wells in London). Combining choreography, artistic direction and company management, he carries a complete vision of contemporary hip-hop on national and international stages.",
        "Ouili Nana er hip-hop-koreograf og danser, grunnlegger av Compagnie THT. Utdannet i økonomi (Paris I Panthéon-Sorbonne og Université de Montpellier) er han kjent for prisbelønt koreografisk arbeid, blant annet «FLEUR» (førstepris ved Theater Without Funds-festivalen i Alexandria, 2019) og verk utvalgt av internasjonale festivaler som Détours i Brussel og San Francisco International Hip Hop Dance Festival. Som danser har han samlet mange utmerkelser i internasjonale battles, inkludert tredjeplass ved Battle of the Year France (2016) og finaler i Praha, København og Manchester. Det tekniske grunnlaget spenner fra bboying til house dance, med kunstneriske samarbeid (Compagnie Black Blanc Beur, Yeah Yellow) og internasjonale turnéer (Breakin’ Convention US, Sadler’s Wells i London). Han forener koreografi, kunstnerisk ledelse og kompaniledelse og bærer en helhetlig visjon for samtidsbasert hip-hop på nasjonale og internasjonale scener.",
    ),
]

# Mark a few wording choices for native review
UNCERTAIN_STRINGS.extend(
    [
        "nb: «SKAPE · EN DUO» (CREATION · A DUO): confirm natural billing Norwegian.",
        "nb: «Honorarer» for performance fees (vs. «Forestillingspriser»).",
        "nb: «turnépakke» for touring pack.",
        "nb: FLEUR paragraph with [REDACTED] token left as in EN bundle.",
        "nb: wording for «neglect» in FLEUR flower paragraph (forsømmelse).",
        "en: «Credits» for French «Distribution» on Cherche page.",
    ]
)


def apply_pairs(template: str, pairs: list[tuple[str, str]]) -> str:
    for src, dst in sorted(pairs, key=lambda x: -len(x[0])):
        template = template.replace(src, dst)
    return template


def apply_windows_creation_year(template: str) -> str:
    return apply_pairs(template, WINDOWS_CREATION_YEAR_PAIRS)


def apply_fr_native_copy(template: str, *, protect: tuple[str, ...] = ()) -> str:
    """Replace awkward FR copy; skip protected fragments (e.g. Ouili homepage agenda)."""
    tokens: list[tuple[str, str]] = []
    for i, fragment in enumerate(protect):
        if not fragment or fragment not in template:
            continue
        token = f"__THT_FR_PROTECT_{i}__"
        template = template.replace(fragment, token, 1)
        tokens.append((token, fragment))
    template = apply_pairs(template, FR_NATIVE_PAIRS)
    for token, fragment in tokens:
        template = template.replace(token, fragment)
    return template