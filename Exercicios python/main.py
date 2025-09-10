nome = input("Digite o seu nome: ")
ano = input("Digite o ano: ")
diciplina = input("Digite o nome da diciplina: ")
num1 = float(input("Digite a nota do primeiro bimestre: "))
num2 = float(input("Digite a nota do segundo bimestre: "))
num3 = float(input("Digite a nota do terceiro bimestre: "))
num4 = float(input("Digite a nota do quarto bimestre: "))

media = (num1 + num2 + num3 + num4) / 4

print(f"O aluno {nome},que está no {ano} ano, ficou com a media {media:.2f} em {diciplina}")

if media >= 8:
    print("Aprovado")
elif media >= 5:
    print("Recuperação")
else:
    print("Reprovado")





