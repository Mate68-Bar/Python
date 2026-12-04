T = input("Saisir une chaîne de caractères : ")

taille = 0
for _ in T:
    taille += 1
print("Taille :", taille)

voyelles = "aeiouyAEIOUY"
nb_voyelles = 0
for c in T:
    if c in voyelles:
        nb_voyelles += 1

if taille > 0:
    pourcentage = (nb_voyelles / taille) * 100
else:
    pourcentage = 0.0
print("Pourcentage de voyelles :", pourcentage, "%")

mot = "wagon"
taille_mot = 5
T_min = ""
for c in T:
    if 'A' <= c <= 'Z':
        T_min += chr(ord(c) + 32)
    else:
        T_min += c

premier_indice = -1
occurrences = 0

for i in range(taille - taille_mot + 1):
    correspond = True
    for j in range(taille_mot):
        if T_min[i + j] != mot[j]:
            correspond = False
            break
    if correspond:
        if premier_indice == -1:
            premier_indice = i
        occurrences += 1

if premier_indice != -1:
    print("La chaîne 'wagon' existe, début à l'indice :", premier_indice)
else:
    print("La chaîne 'wagon' n'existe pas.")

print("Nombre d'occurrences de 'wagon' :", occurrences)