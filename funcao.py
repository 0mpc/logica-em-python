def saudacao(nome, idade):
    print(nome,"tem", idade, "anos")
    if idade >= 50:
        print("Voce esta velha", nome)
    else:
        print("Voce é novinha", nome)
    if idade >= 80:
        print("Você ja ta capenga ein", nome)
saudacao("Marinete", 78)
saudacao("Suziane", 29)
saudacao("Lucineide", 82)