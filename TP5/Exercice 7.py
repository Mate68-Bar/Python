import os.path
import datetime

f1 = input("Entrez le nom du premier fichier : ")
f2 = input("Entrez le nom du deuxième fichier : ")

if os.path.isfile(f1) and os.path.isfile(f2):
    taille1 = os.path.getsize(f1)
    taille2 = os.path.getsize(f2)
    print(f"Taille de {f1} : {taille1} octets")
    print(f"Taille de {f2} : {taille2} octets")

    mtime1 = os.path.getmtime(f1)
    mtime2 = os.path.getmtime(f2)

    if mtime1 > mtime2:
        date_modif = datetime.datetime.fromtimestamp(mtime1)
        print(f"Le fichier le plus récent est {f1}, modifié le {date_modif}")
    elif mtime2 > mtime1:
        date_modif = datetime.datetime.fromtimestamp(mtime2)
        print(f"Le fichier le plus récent est {f2}, modifié le {date_modif}")
    else:
        date_modif = datetime.datetime.fromtimestamp(mtime1)
        print(f"Les deux fichiers ont été modifiés en même temps le {date_modif}")
else:
    print("Un ou les deux fichiers n'existent pas.")