def e_par(numero):
    return numero % 2 == 0

numeros =  [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]

for numero in numeros:
    if e_par(numero):
        print(numero,"é par")
    else:
        print(numero,"é impar")
    if numero >= 4:
        print("quatro é par :)")
