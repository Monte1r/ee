
preco=float(input("digite um preco qualquer: "))
descontoper=int(input("aplique um desconto: "))
def Desconto (preco, descontoper):
    if descontoper >=20:
        desconto=preco*(descontoper/100)
        precofinal=preco - desconto
        return precofinal
    else:
        return preco
precofinal = Desconto(preco, descontoper)
if precofinal != preco:
    print(f"Preço com desconto aplicado: {precofinal:.2f}")
else:
    print(f"Nenhum desconto aplicado. Preço final: {precofinal:.2f}")