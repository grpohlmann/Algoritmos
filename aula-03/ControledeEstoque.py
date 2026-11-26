print(".: Sistema de Controle de Estoque :.")

nome = input("Informe o nome do produto: ")
qntProduto = int(input("Informe a quantidade em estoque: "))
vendas = []

for i in range(4):
    venda = int(input(f"Informe o número de vendas no {i+1}º mês: "))
    vendas.append(venda)

media = sum(vendas) / len(vendas)

if media <= qntProduto:
    resultado = "Estoque Adequado"
elif media > qntProduto and qntProduto > 0:
    resultado = "Estoque Baixo"
else:
    resultado = "Produto Esgotado"

print("{Detalhes do Produto}")
print(f"Nome do Produto: {nome}")
print(f"Média das vendas: {media}")
print(f"Estoque atual: {qntProduto}")
print(f"Situação do estoque: {resultado}")