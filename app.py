import os

def exibir_nome_do_programa():
    print('Sabor Express\n')

def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Ativar restaurante')
    print('4. Sair\n')

def finalizar_app():
    os.system('cls')
    print('Encerrando programa')

def escolher_opcao():
    opcao_escolhida = int(input('Escolha uma opção: '))
    print('Você escolheu a opção', opcao_escolhida)

    if opcao_escolhida == 1:
        print('Cadastrar restaurante')

    elif opcao_escolhida == 2:
        print('Listar restaurantes')

    elif opcao_escolhida == 3:
        print('Ativar restaurante')

    elif opcao_escolhida == 4:
        finalizar_app()

    else:
        print('Opção inválida')

def main():
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()

if __name__ == '__main__':
    main()
