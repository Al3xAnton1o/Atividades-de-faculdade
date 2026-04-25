#nota1 = int(input("Digite a nota da sua materia de matematica de 0 a 10( apenas numero inteiros): "))
#nota2 = int(input("Digite a nota da sua materia de portugues de 0 a 10( apenas numero inteiros): "))
#nota3 = int(input("Digite a nota da sua materia de ciencias de 0 a 10( apenas numero inteiros): "))

#if (nota1 >= 7) and (nota2 >= 7) and (nota3 >= 7):
#    print("Parabéns, você passou de ano!") 
#else:    print("Infelizmente, você não passou de ano. Estude mais para a próxima!") 

#nota1 = 2
#if (nota1+nota1 < 4):
#    print("A soma é menor que 4")
#else:   
#    print("A soma é maior ou igual a 4")

#nota1 = 7
#nota2 = 3
#if (nota1 // nota2 == 1+1):
#    print("A divisão inteira é igual a 2")
#else:   
#    print("A divisão inteira é diferente de 2")

#valor1 = 3**2
#valor2 = 4**2
#if (valor1 + valor2 == 25):
#    print("A soma dos quadrados é igual a 25")
#else:
#    print("A soma dos quadrados é diferente de 25")

#soma = 2+4+6
#if (soma == 12):
#    print("A soma é igual a 12")
#else:
#    print("A soma é diferente de 12")

idade = int(input("Digite a sua idade: "))
if (idade > 60):
    print("Você tem os direitos ao beneficio do inss")
else:
    print("Você não tem os direitos ao beneficio do inss")

dano = int(input("Digite o valor do dano causado: "))
escudo = int(input("Digite o valor do escudo: "))
if (dano > 10 and escudo <= dano):
    print("O dano é maior que o escudo, você perdeu!")
else: ( dano >= 10 and escudo >= dano)
print("O dano é menor que o escudo, você sobreviveu!")
