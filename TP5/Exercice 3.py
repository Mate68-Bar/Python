texte = input("Entrez un mot ou une phrase : ")

epuree = ""
i = 0
while i < len(texte):
    c = texte[i]
    if c.isalpha():
        epuree += c.lower()
    i += 1

if epuree == epuree[::-1]:
    print("C'est un palindrome !")
else:
    print("Ce n'est pas un palindrome.")