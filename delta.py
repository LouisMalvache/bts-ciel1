from math import*
A = float(input("entrez la valeur de A : "))
B = float(input("entrez la valeur de B : "))
C = float(input("entrez la valeur de C : "))

delta = B**2-4*A*C

if delta > 0 :
    print ("x1 =" ,(-B - sqrt(delta))/(2*A))
    print ("x2 =" ,(-B + sqrt(delta))/(2*A))
elif delta == 0 :
    print ("x =", (-B)/(2*A))

else :
    print (None)





