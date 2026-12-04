def total_ventes(d):
    return sum(d.values())


def meilleur_vendeur(d):
    maximum = max(d.values())
    return [nom for nom in d if d[nom] == maximum]