def etudiants(chaine):
    d = {}
    lignes = chaine.split("\n")

    for ligne in lignes:
        numero, nom, prenom = ligne.split(";")
        d[numero] = prenom + " " + nom

    return d