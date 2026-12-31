def prix_course(compteur, heure):
    if heure > 23 or heure < 0 or compteur < 0 :
        return "erreur"
    elif heure >= 20 or heure <= 6 :
        return compteur * 1.5
    else :
        return compteur

assert prix_course(20,21) == 30
assert prix_course(14,16) == 14
assert prix_course(5,3) == 7.5

print("la fonction est valide")

print(prix_course(30, 4))

print(prix_course(5,24))




