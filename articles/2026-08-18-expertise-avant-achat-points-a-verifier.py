# -*- coding: utf-8 -*-
"""Expertise avant achat : ce qu’il faut vérifier

Article du site btpexpertise.fr. Modifiez le texte entre les guillemets,
enregistrez avec Ctrl+S, puis lancez build.py et publier.py.

Tant que la ligne  "brouillon": True,  est presente, l'article n'existe
pas sur le site : ni page, ni vignette, ni plan du site. Supprimez-la
pour le mettre en ligne.
"""

ARTICLE = {
    "slug": "expertise-avant-achat-points-a-verifier",
    "zone": "cote-azur",
    "titre": ("Expertise avant achat immobilier : les points à vérifier "
              "avant de signer"),
    "titre_court": "Expertise avant achat : ce qu’il faut vérifier",
    "date": "2026-08-18",
    "date_affichee": "18 août 2026",
    "image": "article-avant-achat.webp",
    "resume": (
        "Fissures, humidité, toiture, électricité, extensions non déclarées : les points "
        "qu’un expert examine avant un compromis, et ce que la découverte d’un défaut "
        "change à votre négociation."
    ),
    "meta_description": (
        "Ce qu’un expert en bâtiment vérifie avant l’achat d’un bien dans le 06 ou le 83 : "
        "fissures, humidité, toiture, conformité des travaux."
    ),
    "corps": [
        ("p", "Sur la Côte d’Azur, la tension du marché pousse à décider vite. Une visite "
              "de trente minutes, un coup de cœur, une offre le soir même : c’est le "
              "scénario habituel. Or les diagnostics obligatoires remis par le vendeur ne "
              "disent presque rien de l’état réel du bâtiment."),
        ("h2", "Ce que les diagnostics obligatoires ne couvrent pas"),
        ("p", "Le dossier de diagnostic technique traite l’amiante, le plomb, les termites, "
              "l’électricité, le gaz, la performance énergétique et les risques naturels. "
              "Il ne dit rien de :"),
        ("ul", ["La solidité de la structure et l’origine des fissures",
                "L’état réel de la toiture et des étanchéités",
                "La qualité d’exécution des travaux déjà réalisés",
                "La conformité des extensions, vérandas ou combles aménagés",
                "Le coût des travaux à prévoir dans les cinq ans"]),
        ("citation", "Un diagnostic obligatoire protège le vendeur. Une expertise avant "
                     "achat protège l’acheteur. Ce ne sont pas les mêmes documents, ni le "
                     "même objectif."),
        ("h2", "Les points examinés lors d’une expertise avant achat"),
        ("p", "La visite porte sur l’ensemble des éléments visibles et accessibles :"),
        ("ul", ["<strong>Structure</strong> : fissures, affaissements, déformations de "
                "planchers, état des fondations apparentes",
                "<strong>Humidité</strong> : remontées capillaires, condensation, traces "
                "d’infiltration en sous-sol et en pied de mur",
                "<strong>Couverture et étanchéité</strong> : tuiles, zinguerie, "
                "toitures-terrasses, évacuations pluviales",
                "<strong>Menuiseries</strong> : étanchéité à l’air et à l’eau, état des "
                "appuis et des seuils",
                "<strong>Travaux antérieurs</strong> : qualité d’exécution, respect des "
                "règles de l’art, autorisations d’urbanisme",
                "<strong>Copropriété</strong> : état des parties communes et travaux votés "
                "à venir, souvent sous-estimés dans le budget"]),
        ("h2", "Les signaux qui doivent faire ralentir"),
        ("p", "Certaines observations justifient de suspendre la décision le temps d’une "
              "analyse approfondie :"),
        ("ul", ["Des fissures en escalier sur une façade, surtout dans le Var où le "
                "retrait-gonflement des argiles est fréquent",
                "Des reprises de peinture récentes et localisées, qui masquent parfois "
                "une trace d’humidité",
                "Une extension ou une véranda sans trace d’autorisation d’urbanisme",
                "Un plancher qui sonne creux ou qui présente une pente perceptible",
                "Une toiture-terrasse sans relevé d’étanchéité visible"]),
        ("h2", "Ce que l’expertise change concrètement"),
        ("p", "Le rapport ne se contente pas de constater : il chiffre. Savoir qu’une "
              "toiture devra être reprise pour 25 000 euros dans les trois ans transforme "
              "la discussion sur le prix. Dans bien des dossiers, l’expertise se rembourse "
              "dès la première négociation."),
        ("p", "Et lorsque le bien est sain, le rapport a une autre valeur : celle de signer "
              "sans arrière-pensée."),
        ("h2", "À quel moment faire intervenir l’expert ?"),
        ("p", "Idéalement <strong>avant la signature du compromis</strong>. C’est là que "
              "la marge de négociation est la plus large. Si le compromis est déjà signé, "
              "l’intervention reste utile pendant le délai de rétractation, ou pour "
              "préparer la suite si un vice apparaît."),
        ("citation", "Vous visitez un bien dans les Alpes-Maritimes ou le Var ? Une visite "
                     "d’expert avant le compromis coûte une fraction de ce qu’un désordre "
                     "structurel coûtera une fois la vente conclue."),
    ],
}
