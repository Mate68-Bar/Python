def compter_lettres(liste):
    d = {}

    for nom in liste:
        for lettre in nom.lower():
            if lettre.isalpha():
                if lettre in d:
                    d[lettre] += 1
                else:
                    d[lettre] = 1

    return dict(sorted(d.items()))