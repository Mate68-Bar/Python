import datetime


def assurance(age, annee_permis, nb_accidents, anciennete):
    annee_courante = datetime.datetime.now().year

    if (nb_accidents < 0 or
            anciennete < 0 or
            age < 16 or
            annee_permis > annee_courante or
            (annee_courante - anciennete) < annee_permis):
        return "Anomalie"

    tarifs_base = {
        (False, False): ["Rouge", "Refus", "Refus", "Refus"],
        (False, True): ["Orange", "Rouge", "Refus", "Refus"],
        (True, False): ["Orange", "Rouge", "Refus", "Refus"],
        (True, True): ["Vert", "Orange", "Rouge", "Refus"]
    }

    fidelite = {
        "Rouge": "Orange",
        "Orange": "Vert",
        "Vert": "Bleu"
    }

    profil = (age >= 25, (annee_courante - annee_permis) >= 2)
    index_acc = min(nb_accidents, 3)
    tarif = tarifs_base[profil][index_acc]

    if anciennete > 1 and tarif in fidelite:
        tarif = fidelite[tarif]

    return tarif


resultats = {}
while True:
    nom = input("Nom du conducteur (ou 'stop' pour terminer) : ")
    if nom.lower() == "stop":
        break
    age = int(input("Âge : "))
    annee_permis = int(input("Année d'obtention du permis : "))
    nb_accidents = int(input("Nombre d'accidents : "))
    anciennete = int(input("Ancienneté chez l'assureur (en années) : "))

    resultats[nom] = assurance(age, annee_permis, nb_accidents, anciennete)

print(resultats)
