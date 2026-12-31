def factorielle(n):
    resultat = 1
    for i in range(1, n+1):
        resultat = resultat * i    
    return resultat


print(factorielle(5))
print(factorielle(0))
print(factorielle(6))

def est_carre_parfait(nombre):