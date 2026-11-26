print(".: Sistema de Notas :.")

notas=[] #Atribui vetor à vartiável notas

nome = input("Digite o nome do aluno: ") # Entrada de valor através do console na variável nome

for i in range(4):
    nota = float(input(f"Digite a {i+1}º nota: ")) # Laço de repetição de 4 voltas
    notas.append(nota) #adiciona notas ao final do vetor

freq = float(input("Digite a frequência do aluno: "))

media = sum(notas) / len(notas)

if media >= 7.0 and freq >= 75:
    print(f"O aluno está aprovado com média {media}!")
elif freq < 75:
    print("O aluno está reprovado por falta.")
else:
    print(f"O aluno está reprovado com média {media}.")