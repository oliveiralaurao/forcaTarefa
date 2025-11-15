import random

objetos = ['ARROZ', 'FEIJÃO', 'MACARRÃO']
cidades=[]
comidas=[]

print("*********************************")
print("***Bem vindo ao jogo da Forca!***")
print("*********************************")
resp = input('Deseja iniciar? (S - Sim  ||  N - Não)\n')

if resp == 'S':
    erros = 0
    categoria = input('Escolha uma categoria: Objetos, Comidas ou Cidade.\n')
    if categoria == 'Objetos':
        tamanho = len(objetos)-1
        sorteio = random.randint(1, tamanho)
        palavra_aleatoria = objetos[sorteio]

        pal_secreta = list('_' * len(palavra_aleatoria))
        print(pal_secreta.remove("''"))
        while erros < 7:
            letra_digitada = input('Digite somente uma letra: \n').upper()
            if letra_digitada in palavra_aleatoria:
                print('oi')
            else:
                erros = erros+1
                print("  _______     ")
                print(" |/      |    ")

                if erros == 1:
                    print(" |      (_)   ")
                    print(" |            ")
                    print(" |            ")
                    print(" |            ")

                if erros == 2:
                    print(" |      (_)   ")
                    print(" |      \     ")
                    print(" |            ")
                    print(" |            ")

                if erros == 3:
                    print(" |      (_)   ")
                    print(" |      \|    ")
                    print(" |            ")
                    print(" |            ")

                if erros == 4:
                    print(" |      (_)   ")
                    print(" |      \|/   ")
                    print(" |            ")
                    print(" |            ")

                if erros == 5:
                    print(" |      (_)   ")
                    print(" |      \|/   ")
                    print(" |       |    ")
                    print(" |            ")

                if erros == 6:
                    print(" |      (_)   ")
                    print(" |      \|/   ")
                    print(" |       |    ")
                    print(" |      /     ")

                if erros == 7:
                    print(" |      (_)   ")
                    print(" |      \|/   ")
                    print(" |       |    ")
                    print(" |      / \   ")

                print(" |            ")
                print("_|___         ")
                print()

    elif categoria == 'Comida':
        print('Tá')
    elif categoria == 'Cidade':
        print('Tá')
    else:
        print('Categoria Inválida')

else:
    print('Que pena, até breve então')
