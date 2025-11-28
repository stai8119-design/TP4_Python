seuil = 10  

try:
    note = float(input("Entrez la note de l'étudiant : "))
except ValueError:
    print("Saisie invalide.")
    exit(1)
if note < 0 or note > 20:
     print("La note doit etre entre 0 et 20")
if note >= seuil:
    print("Admis")
    if note >= 10 and note < 12:
        print("Mension passable")
    elif note >= 12 and note < 14:
        print("Mension assez bien")
    elif note >= 14 and note <16:
        print("Mension bien")
    elif note >= 16 and note <=20:
        print("Mension tres bien")    
else:
    print("Refusé")
    if note >= 8:
        print("Rattrapage possible")
         
    
    
    