import os

restaurantes = [{'nome': 'Scalabrin', 'categoria': 'Pães Sovados', 'ativo': False},
                {'nome': 'Gulu', 'categoria': 'Salgados sem Forma', 'ativo': True},
                {'nome': 'Cantina da Fran', 'categoria': 'Comida Caseira', 'ativo': False}]
'''Listas e dados dos restaurantes.

Input: - nome
       - categotia
       - ativo: True ou False

Output: - lista com todos esses dados preenchidos'''

def exibir_nome_do_programa():
    
    '''responsável em nomer o app.
    
    Input: - Apresentar o nome do apricativo
           - fonte desejada pulando uma linha
           -pular uma linha
    
    Output: - Sabor express'''
    
    print('Ｓａｂｏｒ Ｅｘｐｒｅｓｓ\n')
    

def exibir_opcoes():
    
    '''Função responsavel em trazer as opções que o app apresenta.
    
    Input: - cadastrar
           - listar
           - alterar estado
           - sair 
    Output: Exibir todas as opçoes validas'''

    print('1. Cadastrar restaurante')
    print('2. Listar restaurante')
    print('3. Alternar estado do restaurante')
    print('4. Sair\n')
    
def finalizar_app():
    '''Responsável em finalizar o app.
    
    Input: exibir um subtitulo
     
    Output: Apresentar a frase Finalizar o app'''
    exibir_subtitulo('Finalizar o app')
 
def voltar_ao_menu_principal():
    '''Essa função é responsavel em voltar ao menu principal do app.
    
    Input: - Levar o usuario de qualquer maneira para o menu principal
     
    Output: - Qualquer tecla que o usuário utilizar irá leva-lo ao menu principal'''
    
    input('\nDigite uma tecla para voltar ao menu principal' )
    main()
    
def opcao_invalida():
    '''Responsável em alertar que a opção digitada é invalida e trazer para o menu princial para tentar novamente.
    
    Input: - Opção contraria da esperada será considerada inválida
     
    Output: - qualquer tecla que o usuário utilixar irá leva-lo ao menu principal '''
    
    print('Opção Inválida"\n')
    voltar_ao_menu_principal()
    
def exibir_subtitulo(texto):
    '''Responsavel pelo subtítulo. 
    
    Input: - Tornar as opções do app como subtitulo.
    
    Output: Exibir as opções solicitadas de acordo com o desejo do usuário'''

    os.system('cls')
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print
    
def cadastrar_novo_restaurante():
    '''Essa função é responsável por cadastrar um novo restaurante.
    
    Input: - Nome do restaurante
           - Categoria

    Output: Adiciona um novo restaurante à lista de restaurantes'''
    
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')
    dados_do_restaurante = {'nome': nome_do_restaurante, 'categoria': categoria, 'ativo': False}
    restaurantes.append(dados_do_restaurante)
    print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!\n')
   
    voltar_ao_menu_principal()
    
def listar_restaurantes():
    '''Função responsável em listar os restaurantes. 
     
    Input: - Nome do restaurante
           - Categoria
           - Status

    Output: Apresentar todos os restaurantes cadastrados'''
    
    exibir_subtitulo('Listando os Restaurantes')
    
    print(f'{'Nome do restaurante'.ljust(22)} | {'Categoria'.ljust(20)} | Status')   
    for restaurante in restaurantes:
        nome_restaurante = restaurante ['nome']
        categoria = restaurante ['categoria']
        ativo = 'Ativado' if restaurante['ativo'] else 'Desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')
    
    voltar_ao_menu_principal()
    
def alternar_estado_restaurante():
    '''Essa função é responsável em ativar ou desativar um restaurante
    
     Input: - Ativado
            - Desativado

    Output: Ativar ou Desativar Restaurante solicitado pelo usuário'''
    
    exibir_subtitulo('Alternando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alternar o estado: ')
    restaurante_escontrado = False
    
    for restaurante in restaurantes:
        if nome_restaurante == restaurante['nome']:
            restaurante_escontrado = True
            restaurante['ativo'] = not restaurante['ativo']
            mensagem = f'O restaurante {nome_restaurante} foi ativado com sucesso' if restaurante['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)
            
    if not restaurante_escontrado:
        print('O restaurante não foi encontrado')
    
    voltar_ao_menu_principal()
    
def escolher_opcao():
    '''Essa função é responsável em apresentar as opções validas do app.
    
     Input: - Cadastrar Restaurante
            - Listar Restaurante
            - Digite o nome do restaurante que deseja alternar o estado
            - Finalizar o app

    Output: Listar todas as opções que o App apresenta'''
    
    try:
        opcao_escolida = int(input('Escolha uma opção: '))
                    #ou
        #opcao_escolida = int(opcao_escolida)
        if opcao_escolida == 1:
            cadastrar_novo_restaurante()
            print('Cadastrar Restaurante')
        elif opcao_escolida == 2:
            print('Listar Restaurantes')
            listar_restaurantes()
        elif opcao_escolida == 3:
           alternar_estado_restaurante()
        elif opcao_escolida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()       
    
def main():
    '''Função do programa principal.
    
    Input: - Exibir o nome do programa
           - Exibir opções
           - Escolher opções
           
    Output: Pagina principla do app.'''
    
    os.system('cls')
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()
    
if __name__=='__main__':
    main()                                                                                                                        
        
