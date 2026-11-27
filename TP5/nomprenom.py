nom1 = input("Nom 1 : ").upper()
prenom1 = input("Prénom 1 : ").capitalize()

nom2 = input("Nom 2 : ").upper()
prenom2 = input("Prénom 2 : ").capitalize()

if (nom1, prenom1) <= (nom2, prenom2):
    print(prenom1, nom1)
    print(prenom2, nom2)
else:
    print(prenom2, nom2)
    print(prenom1, nom1)