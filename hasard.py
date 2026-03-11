from random import*
def hasard( e=0):
    for i in range(100):
        print (randint(1, 100))
        e = e+1
    return e
#mavat = hasard()
#print("Nombre de tirages :", mavat )
    

def trois_des():
    de1 = randint(1, 6)
    de2 = randint(1, 6)
    de3 = randint(1, 6)
    print("Dé 1 :", de1)
    print("Dé 2 :", de2)    
    print("Dé 3 :", de3)
    somme = de1 + de2 + de3
    return somme

#resultat = trois_des()
#print("Résultat des trois dés :", resultat)




def lancer_de_trois_des():
    for i in range(50):
        de1 = randint(1, 6)
        de2 = randint(1, 6)
        de3 = randint(1, 6)
        print("Lancer", i+1, ": ", de1, de2, de3)
#lancer_de_trois_des()


def lancer_deux_des():
    for i in range(200):
        de1 = randint(1, 8)
        de2 = randint(1, 8)
        print("Lancer", i+1, ": ", de1, de2)

#lancer_deux_des()


def de_pipe():
    r = random()
    if r < 0.10:
        return 1
    elif r < 0.25:
        return 2
    elif r < 0.40:
        return 3
    elif r < 0.55:
        return 4
    elif r < 0.70:
        return 5
    else:
        return 6
#print("Résultat du dé pipe :", de_pipe())


def de_pipe2():
    r = random()
    if r < 0.1252:
        return 1
    elif r < 0.1252 + 0.1309:
        return 2
    elif r < 0.1252 + 0.1309 + 0.2157:
        return 3
    elif r < 0.1252 + 0.1309 + 0.2157 + 0.1987:
        return 4
    elif r < 0.1252 + 0.1309 + 0.2157 + 0.1987 + 0.1123:
        return 5
    else:
        return 6
#print("Résultat du dé pipe 2 :", de_pipe2())



def groupes_deux(nom_eleves):
    shuffle(nom_eleves)
    groupes = []
    for i in range(0, len(nom_eleves), 2):
        if i+1 < len(nom_eleves):
            groupes.append((nom_eleves[i], nom_eleves[i+1]))
        else:
            groupes.append((nom_eleves[i], None))  # Gérer le cas d'un nombre impair d'élèves
    return groupes

# Exemple d'utilisation
eleves = ["Alice", "Bob", "Charlie", "David", "Eva", "Frank"]
groupes = groupes_deux(eleves)


