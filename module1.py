AbscisseA = int(input("entrez la valeur de xa : "))
OrdonneA = int(input("entrez la valeur de ya : "))
abscisseB = int(input("entrez la valeur de xb : "))
OrdonneB = int(input("entrez la valeur de yb : "))

coefdirecteur = (OrdonneB-OrdonneA)/(abscisseB-AbscisseA)
print(" a = ",coefdirecteur)
ordonneOrigine = OrdonneA-(coefdirecteur*AbscisseA)
print(" b = ",ordonneOrigine)

print("y =",coefdirecteur," x + ", ordonneOrigine) 