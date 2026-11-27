i = 1
somme_ponderee = 0.0
somme_coeff = 0
note_faible = False

while i <= 5:
    saisie = input(f"Veuillez entrer la note du module {i} et le coefficient correspondant : ")
    parties = saisie.split()
    note = float(parties[0])
    coeff = float(parties[1])

    somme_ponderee += note * coeff
    somme_coeff += coeff
    if note < 8:
        note_faible = True
    i += 1

moyenne = somme_ponderee / somme_coeff
print(f"Moyenne générale  : {moyenne:.2f}")
if moyenne > 10 and not note_faible:
    print("Admis")
else:
    print("Non Admis")