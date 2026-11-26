#Atividades-03: Estruturas de Controle
#Exercício 2
print(".: Programa de comparação de texto :.")
palavra1=str(input("Insira a primeira palavra: "))
palavra2=str(input("Insira a segunda palavra: "))

print("#Teste do operador '>'#")
if palavra1 > palavra2:
    print(f"{palavra1} é maior do que {palavra2}")
else:
    print(f"{palavra2} é maior do que {palavra1}")
print("#Teste do operador '<'#")
if palavra1 < palavra2:
    print(f"{palavra1} é menor do que {palavra2}")
else:
    print(f"{palavra2} é menor do que {palavra1}")
print("#Teste do operador '=='#")
if palavra1 == palavra2:
    print(f"{palavra1} é igual a {palavra2}")
else:
    print("As palavras são diferentes.")
print("#Teste do operador '!='#")
if palavra1 != palavra2:
    print("As palavras são diferentes.")
else:
    print("As palavras são iguais.")
#\\---------------------------------------------------//