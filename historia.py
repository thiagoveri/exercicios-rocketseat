print("Vamos criar uma historinha engraçada!")

# Pedindo as 6 palavras
lugar = input("Digite um lugar: ")
pessoa = input("Digite o nome de uma pessoa famosa: ")
objeto = input("Digite um objeto: ")
cor = input("Digite uma cor: ")
verbo = input("Digite um verbo: ")
numero = input("Digite um número: ")

# Montando a historinha
historia = f"""
Era uma vez em {lugar}, onde {pessoa} encontrou um(a) {objeto} {cor}.
De repente, ele(a) começou a {verbo} tão rápido que ninguém conseguia acreditar.
No final, tudo aconteceu {numero} vezes e virou notícia no mundo todo!
"""

# TESTE

# Mostrando a história final
print("\nAqui está a sua historinha engraçada:\n")
print(historia)