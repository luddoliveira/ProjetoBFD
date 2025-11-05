nome = input("Digite o nome do aluno: ")
nota1 = float(input("Digite a nota 1: "))
nota2 = float(input("Digite a nota 2: "))
media = (nota1 + nota2)/2

if media>=7:
    print(f"O aluno(a) {nome} foi aprovado(a) com média {media}.")
elif media>=4:
    print(f"O aluno(a) {nome} está em recuperação com média {media}.")
else:
    print(f"O aluno(a) {nome} foi reprovado(a) com média {media}.")
