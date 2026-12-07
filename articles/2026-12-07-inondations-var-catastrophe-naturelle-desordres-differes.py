# -*- coding: utf-8 -*-
"""Après une inondation : les dégâts qui apparaissent plus tard

Article du site btpexpertise.fr. Modifiez le texte entre les guillemets,
enregistrez avec Ctrl+S, puis lancez build.py et publier.py.

Tant que la ligne  "brouillon": True,  est presente, l'article n'existe
pas sur le site : ni page, ni vignette, ni plan du site. Supprimez-la
pour le mettre en ligne.
"""

ARTICLE = {
    "slug": "inondations-var-catastrophe-naturelle-desordres-differes",
    "zone": "cote-azur",
    "titre": ("Après les inondations d’octobre dans le Var : déclarer, constater, "
              "et surveiller les dégâts qui apparaissent plus tard"),
    "titre_court": "Après une inondation : les dégâts différés",
    "date": "2026-12-07",
    "date_affichee": "7 décembre 2026",
    "image": "inondations-var-degats-differes.webp",
    "resume": (
        "Trente et une communes du Var ont été reconnues en état de catastrophe "
        "naturelle après les inondations d’octobre. L’eau est partie, mais une "
        "partie des dégâts ne se voit qu’au bout de plusieurs semaines. Voici "
        "comment sécuriser votre dossier et ce qu’il faut surveiller cet hiver."
    ),
    "meta_description": (
        "Inondations d’octobre 2026 dans le Var : délai de déclaration après "
        "l’arrêté de catastrophe naturelle, dégâts différés à surveiller, rôle "
        "d’une expertise indépendante."
    ),
    "corps": [
        ("p", "Les 19 et 20 octobre, un épisode méditerranéen a provoqué inondations "
              "et coulées de boue dans une grande partie du Var. Deux arrêtés "
              "interministériels ont depuis reconnu l’état de catastrophe naturelle "
              "dans trente et une communes du département : dix-neuf fin octobre, "
              "puis douze autres par un arrêté publié au Journal officiel le "
              "21 novembre, parmi lesquelles Saint-Raphaël, Six-Fours-les-Plages, "
              "Le Luc, Carcès, Cotignac ou La Valette-du-Var. Les Alpes-Maritimes "
              "ont été placées à leur tour en vigilance orange le 25 novembre."),
        ("p", "Pour beaucoup de propriétaires, le plus dur semble passé : la boue a "
              "été évacuée, les pièces ont séché en surface, les meubles abîmés sont "
              "partis. C’est pourtant maintenant que se joue une bonne partie du "
              "dossier, pour deux raisons : les délais de déclaration, et les "
              "désordres qui n’apparaissent qu’avec le temps."),

        ("h2", "L’arrêté ouvre un délai qu’il ne faut pas laisser filer"),
        ("p", "La garantie catastrophe naturelle de votre contrat d’habitation ne "
              "joue que si l’état de catastrophe naturelle est reconnu pour votre "
              "commune et pour l’événement concerné. Une fois l’arrêté publié au "
              "Journal officiel, le Code des assurances vous laisse "
              "<strong>trente jours</strong> pour déclarer à votre assureur les "
              "dommages qui en relèvent, si ce n’est pas déjà fait."),
        ("ul", ["<strong>Vérifiez</strong> que votre commune figure bien dans "
                "l’arrêté, et que la période retenue correspond à la date de votre "
                "sinistre : les annexes précisent l’événement et les dates, qui "
                "peuvent différer d’une commune à l’autre.",
                "<strong>Écrivez à votre assureur</strong> en visant l’arrêté, même "
                "si vous avez déjà signalé le sinistre en octobre : votre première "
                "déclaration reste valable, mais le rattachement à l’arrêté évite "
                "toute discussion.",
                "<strong>Gardez une preuve d’envoi</strong> : lettre recommandée avec "
                "accusé de réception ou déclaration en ligne dont vous conservez la "
                "confirmation."]),
        ("p", "Pour l’arrêté publié le 21 novembre, le plus prudent est de considérer "
              "que le délai expire le 21 décembre 2026. Si votre commune a été "
              "touchée mais ne figure dans aucun arrêté, c’est la mairie qui porte "
              "la demande de reconnaissance : signalez-lui vos dégâts, et déclarez-"
              "les quand même à votre assureur au titre des autres garanties de "
              "votre contrat."),
        ("p", "Une franchise légale reste à votre charge, fixée à 380 euros pour les "
              "biens à usage d’habitation. Le reste dépend de votre contrat et de "
              "l’évaluation des dommages — d’où l’importance de les décrire "
              "complètement."),

        ("h2", "Ce que l’eau laisse derrière elle"),
        ("p", "Une inondation ne mouille pas seulement ce qu’on voit. L’eau remonte "
              "dans les matériaux poreux, s’infiltre derrière les doublages et sous "
              "les revêtements, et se retire beaucoup plus lentement qu’elle n’est "
              "arrivée. Dans les maisons de plain-pied de la plaine de l’Argens ou "
              "des vallons du centre Var, les désordres suivants apparaissent "
              "souvent plusieurs semaines après l’événement :"),
        ("ul", ["<strong>Les cloisons et doublages en plâtre</strong> qui gonflent, "
                "se déforment ou perdent leur tenue en pied de mur.",
                "<strong>Les isolants</strong> placés derrière les doublages, qui "
                "restent gorgés d’eau et ne sèchent pratiquement jamais sans "
                "dépose.",
                "<strong>Les sols</strong> : parquets qui tuilent, carrelages qui "
                "sonnent creux ou se décollent, chapes qui conservent l’humidité.",
                "<strong>Les menuiseries intérieures</strong> qui gonflent et "
                "frottent, les plinthes qui se décollent.",
                "<strong>Les moisissures</strong>, qui se développent dès que le "
                "chauffage reprend et que les pièces sont refermées pour l’hiver.",
                "<strong>Les efflorescences et le salpêtre</strong> qui remontent "
                "en pied de mur au fil du séchage."]),
        ("p", "Plus rarement, mais plus gravement, les sols saturés et les coulées "
              "de boue peuvent affecter les fondations, les murs de soutènement ou "
              "les dallages, surtout sur les terrains en pente. Une fissure qui "
              "apparaît ou s’ouvre dans les mois qui suivent mérite d’être "
              "regardée de près, et rapprochée de l’événement."),
        ("citation", "Un mur sec au toucher n’est pas un mur sec. Ce qui n’a pas été "
                     "constaté au moment de l’expertise d’assurance devient, des "
                     "mois plus tard, beaucoup plus difficile à rattacher au "
                     "sinistre."),

        ("h2", "Les bons réflexes pendant l’hiver"),
        ("p", "Le séchage d’un bâtiment inondé prend des semaines, parfois des mois. "
              "Quelques précautions évitent d’aggraver la situation ou de fragiliser "
              "votre dossier :"),
        ("ul", ["<strong>Ne refermez pas trop vite</strong> : repeindre ou reposer "
                "un revêtement sur un support encore humide enferme l’eau, et le "
                "désordre réapparaît.",
                "<strong>Ventilez et chauffez modérément</strong>, de façon "
                "régulière, plutôt que de pousser le chauffage d’un coup.",
                "<strong>Faites contrôler l’installation électrique</strong> par un "
                "électricien qualifié si elle a été immergée, avant toute remise "
                "sous tension durable.",
                "<strong>Continuez à photographier</strong> : une auréole qui "
                "s’étend, un carrelage qui se décolle, une fissure nouvelle — "
                "datées, ces photos montrent l’évolution."]),
        ("p", "Si un nouveau désordre apparaît, signalez-le sans attendre à votre "
              "assureur en le rattachant au sinistre déjà déclaré. Il est bien plus "
              "simple de compléter un dossier ouvert que d’en défendre un nouveau "
              "plusieurs mois après."),

        ("h2", "Quand un avis technique indépendant est utile"),
        ("p", "Dans un dossier de catastrophe naturelle, l’expert missionné par "
              "l’assurance évalue les dommages pour le compte de la compagnie. Son "
              "rôle est légitime, mais il ne voit que ce qui est visible le jour de "
              "sa visite, et ce qui lui est montré. Un regard technique indépendant "
              "se justifie notamment :"),
        ("ul", ["lorsque des <strong>dommages différés</strong> apparaissent après "
                "le passage de l’expert d’assurance ;",
                "lorsque l’évaluation proposée vous semble ne pas couvrir "
                "l’ensemble des travaux nécessaires — par exemple un simple "
                "rafraîchissement des peintures là où les doublages et l’isolant "
                "devraient être déposés ;",
                "lorsque l’assureur attribue une partie des désordres à un défaut "
                "d’entretien ou à une cause antérieure, et que vous n’êtes pas de "
                "cet avis ;",
                "avant d’acheter un bien situé dans une commune touchée, pour savoir "
                "ce qui a été réparé et comment."]),
        ("p", "L’objectif n’est pas d’opposer un rapport à un autre, mais de disposer "
              "d’un constat technique précis, daté et argumenté, sur lequel vous "
              "pouvez vous appuyer pour discuter avec votre assureur. Les décisions, "
              "elles, restent les vôtres."),

        ("h2", "Ce qu’il faut retenir"),
        ("p", "Après une inondation, l’essentiel se joue en deux temps : déclarer "
              "dans les délais une fois l’arrêté publié, puis surveiller pendant "
              "l’hiver les désordres qui se révèlent au séchage. Documenter "
              "régulièrement, ne pas refermer trop tôt et faire constater ce qui "
              "évolue sont les meilleures garanties que votre indemnisation "
              "corresponde aux dommages réels."),
    ],
}
