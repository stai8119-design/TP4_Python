def saisir_notes():
    
    seuil = 10
    notes = []
    MAX_NOTES = 10
    compteur = 0

    while compteur < MAX_NOTES: 
        try:
            entree = input(f"Entrez une note ou 'stop' (Note {compteur+1}/{MAX_NOTES}) : ").strip()
            if entree.lower() == "stop":
                break 
            note = float(entree)
            notes.append(note)
            compteur += 1 
            
        except ValueError:
            print("Valeur incorrecte, merci d'entrer un nombre.")
            continue 
            
    else:
        if compteur == MAX_NOTES:
            print("\nLe nombre maximum de 10 notes a été atteint.")
    print(" Résultat individuel des étudiants:")
    
    for index, note in enumerate(notes, start=1):
        statut = "admis" if note >= seuil else "refusé"
        print(f"Étudiant {index} : note ({note}) ➜ {statut}")
    
    if notes: 
        somme_notes = sum(notes)
        nombre_notes = len(notes)
        moyenne = somme_notes / nombre_notes
        
        print("Le resultat global de la promotion :")
        print(f"Nombre total de notes saisies : {nombre_notes}")
        print(f"Moyenne de la promotion : {moyenne:.2f}")
        if moyenne >= 16:
            mention = "Très Bien (Excellent)"
        elif moyenne >= 14:
            mention = "Bien"
        elif moyenne >= 12:
            mention = "Assez Bien"
        elif moyenne >= 10:
            mention = "Passable (Admis)"
        else:
            mention = "Insuffisant (Refusé)"
            
        print(f"Mention globale : **{mention}**")
        
    else:
        print("Aucune note valide n'a été saisie. Impossible de calculer la moyenne.")

if __name__ == "__main__":
    saisir_notes()