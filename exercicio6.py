Produtos_preços = [20.99, 19.99, 59.89, 67.67]

contador_acima_20 = 0
total = 0

for preco in Produtos_preços:
    total = total + preco 
    if preco > 20.00:
        contador_acima_20 = contador_acima_20 + 1
        print ("Produtos acima de R$20,00", contador_acima_20)
        print("Valor total:", total)
