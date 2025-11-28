mot_cle = "stop"
message =str(input("Taper un message:"))
print("Vous avez saisi :", message)
while message.lower() != mot_cle:
    message = input("Tapez un message (ou 'stop' pour quitter) : ")
    if message.lower() != mot_cle:
        print(f"Vous avez saisi : {message}")

print("Boucle terminée, mot-clé détecté.")
if message =="":
 print("Vous n'avez rien saisi")