##EXERCICIO 1

class Restaurante:
   nome = ''
   categoria = ''
   ativo = False
   
restaurante_Scalabrin = Restaurante()
restaurante_Scalabrin.nome =  'Scalabrin'

# Atribua o valor 'Italiana' ao atributo categoria da instância restaurante_praca da classe Restaurante.
restaurante_Scalabrin.categoria = 'Padaria'

# Acesse o valor do atributo nome da instância restaurante_praca da classe Restaurante.
Nome_do_restaurante = restaurante_Scalabrin.nome

# Verifique o valor inicial do atributo ativo para a instância restaurante_praca e exiba uma mensagem informando se o restaurante está ativo ou inativo.
if restaurante_Scalabrin.ativo:
    print ('O restaurante está ativo.')
else:
    print('O restaurante está inativo.')
    
# Acesse o valor do atributo de classe categoria diretamente da classe Restaurante e armazene em uma variável chamada categoria.
categoria = Restaurante.categoria

# Altere o valor do atributo nome para 'Bistrô'.
        #NÃO
# Crie uma nova instância da classe Restaurante chamada restaurante_pizza com o nome 'Pizza Place' e categoria 'Fast Food'.
restaurante_Gulu = Restaurante()

restaurante_Gulu.nome = 'Irmãos Constante'
restaurante_Gulu.categoria = 'Fast Food'

# Verifique se a categoria da instância restaurante_pizza é 'Fast Food'.
if restaurante_Gulu.categoria == 'Fast Food':
    print('A categoria é Fast Food.')
else:
    print('A categoria não é Fast Food.')
    
# Mude o estado da instância restaurante_pizza para ativo.
restaurante_Gulu.ativo = True

# Imprima no console o nome e a categoria da instância restaurante_praca.
print(f'Nome: {restaurante_Gulu.nome}, Categoria: {restaurante_Gulu.categoria}')





##EXERCICIO 2
#Implemente uma classe chamada Carro com os atributos básicos, como modelo, cor e ano. Crie uma instância dessa classe e atribua valores aos seus atributos.
class Carros:
    modelo = ''
    cor = ''
    ano = int
    
carros = Carros()
carros.modelo = 'Fusca'
carros.cor = 'Azul'
carros.ano = 1996

print(vars(carros))

#Crie uma classe chamada Restaurante com os atributos nome, categoria, ativo e crie mais 2 atributos. Instancie um restaurante e atribua valores aos seus atributos.
class Restaurante:
    nome = ''
    categoria = ''
    ativo = True
    cardapio = ''
    nota = int
    
    
restaurante = Restaurante()
restaurante.nome = 'Cantina da Fran'
restaurante.categoria = 'Comida Caseira'
restaurante.cardapio = 'Cardapio:'
restaurante.nota = 5

print(vars(restaurante))

#Modifique a classe Restaurante adicionando um construtor que aceita nome e categoria como parâmetros e inicia ativo como False por padrão. Crie uma instância utilizando o construtor.
class Restaurante:
    def __init__ (self, nome, categoria, cardapio, nota):
        self.nome = nome
        self.categoria = categoria
        self.ativo = True
        self.cardapio = cardapio
        self.nota = nota
    
           
restaurante = Restaurante()
restaurante.nome = 'Cantina da Fran'
restaurante.categoria = 'Comida Caseira'
restaurante.cardapio = 'Cardapio:'
restaurante.nota = 5

print(vars(restaurante))

#Adicione um método especial __str__ à classe Restaurante para que, ao imprimir uma instância, seja exibida uma mensagem formatada com o nome e a categoria. Exiba essa mensagem para uma instância de restaurante.
class Restaurante:
    def __init__ (self, nome, categoria):
        self.nome = nome
        self.categoria = categoria
        self.ativo = True
        
    def __str__ (self):
        return f'{self.nome} | {self.categoria}'
    
    def listar_restaurantes():
      for restaurante in Restaurante.restaurantes:
         print(f'{restaurante.nome} | {restaurante.categoria} | {restaurante.ativo}, {restaurante.cardapio}, {restaurante.nota}')

restaurante = Restaurante('Cantina da Fran', 'Comida Caseira', 'Cardapio:', 5)

Restaurante.listar_restaurantes()

#Crie uma classe chamada Cliente e pense em 4 atributos. Em seguida, instancie 3 objetos desta classe e atribua valores aos seus atributos através de um método construtor.
class Cliente:
    def __init__(self, nome='', idade=0, email='', telefone=''):
        self.nome = nome
        self.idade = idade
        self.email = email
        self.telefone = telefone

cliente1 = Cliente(nome='Alice', idade=25, email='alice@gmail.com', telefone='123-456-7890')
cliente2 = Cliente(nome='Bob', idade=30, email='bob@gmail.com', telefone='987-654-3210')
cliente3 = Cliente(nome='Charlie', idade=22, email='charlie@gmail.com', telefone='555-123-4567')



##EXERCICIO 3
class Pessoa:
    def __init__(self, nome='', idade=0, profissao=''):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao

    def __str__(self):
        return f'{self.nome}, {self.idade} anos, profissão: {self.profissao}'

    @property
    def saudação(self):
        if self.profissao:
            return f'Olá, sou {self.nome}! Trabalho com {self.profissao}'
        else:
            return f'olá, sou {self.nome}!'

    def aniversario(self):
        self.idade += 1
        
        
        

##EXERCICIO 4
#Crie uma classe chamada ContaBancaria com um construtor que aceita os parâmetros titular e saldo. Inicie o atributo ativo como False por padrão.
class ContaBancaria:
    def __init_(self, titular, saldo):
        self.tilular= titular
        self.saldo= saldo
        self._ativo = False

#Na classe ContaBancaria, adicione um método especial __str__ que retorna uma mensagem formatada com o titular e o saldo da conta. Crie duas instâncias da classe e imprima essas instâncias.
    def __str__(self):
        return f'Conta de {self.tilular} - Saldo: R${self.saldo}'
    
conta1 = ContaBancaria('Carlos', 9000)
conta2 = ContaBancaria('Karol', 100)

print(conta1)
print(conta2)

#Adicione um método de classe chamado ativar_conta à classe ContaBancaria que define o atributo ativo como True. Crie uma instância da classe, chame o método de classe e imprima o valor de ativo.
@classmethod
def ativar_conta(cls, conta):
    conta._ativo = True 

conta3 = ContaBancaria('Cecilia', 50)
print(f'Antes de ativar: Conta ativa? {conta3._ativo}')
ContaBancaria.ativar_conta(conta3)
print(f'Depois de ativar: Conta ativa? {conta3._ativo}')

#Refatore a classe ContaBancaria para utilizar a abordagem "pythonica" na criação de atributos. Utilize propriedades, se necessário.
class ContaBancariaPythonica:
    def __init_(self, titular, saldo):
        self._tilular= titular
        self._saldo= saldo
        self._ativo = False
        
@property
def saldo(self):
    return self._titular

@property
def saldo (self):
    return self._saldo

@property
def ativo(self):
    return self._ativo

#Crie uma instância da classe e imprima o valor da propriedade titular.
conta4 = ContaBancariaPythonica('Margot', 50)
print (f'Titular da cinta 4:0 {conta4.titular}')

#Crie uma classe chamada ClienteBanco com um construtor que aceita 5 atributos. Instancie 3 objetos desta classe e atribua valores aos seus atributos através do método construtor.
class ClienteBanco:
    def __init__(self, nome, idade, endereco, cpf, profissao):
        self.nome = nome
        self.nome = idade 
        self.endereco = endereco
        self.cpf = cpf
        self.profissao = profissao
        
cliente1 = ClienteBanco ('Serena', 2, 'Rua XV', '123.456.789-01', 'Reencarnção de Luna ')
cliente2 = ClienteBanco ('Neguinho', 16, 'Céu', '987.654.321-01', 'Frentista de Nuvens')
cliente3 = ClienteBanco ('O Bernadete', 7, 'Rua XV', '111.222.333-44', 'Transformista')
        
#Crie um método de classe para a conta ClienteBanco.
@classmethod
def criar_conta(cls, titular, saldo_inicial):
    conta = ContaBancariaPythonica (titular, saldo_inicial)
    return conta 
conta_cliente1 = ClienteBanco.criar_conta('Ana', 2000)
print(f'Conta de {conta_cliente1.titular} criada com saldo inicial de R${conta_cliente1.saldo}')


##EXERCICIO 5
#Crie uma classe chamada Livro com um construtor que aceita os parâmetros titulo, autor e ano_publicacao. Inicie um atributo chamado disponivel como True por padrão.
class Livro:
    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.disponivel = True 
        
#Na classe Livro, adicione um método especial str que retorna uma mensagem formatada com o título, autor e ano de publicação do livro. Crie duas instâncias da classe Livro e imprima essas instâncias.
def __str__(self):
    return f' Livro: {self.titulo} | Autor: {self.autor} | Ano de Publicação: {self.ano_publicacao}'

livro1 = Livro('As Vantagens de ser Invisivel', 'Stephen Chbosky', 1999)
livro2 = Livro('Um Dia', 'David Nicholls', 2009)

print(livro1)
print(livro2)

#Adicione um método de instância chamado emprestar à classe Livro que define o atributo disponivel como False. Crie uma instância da classe, chame o método emprestar e imprima se o livro está disponível ou não.
def emprestar(self):
    self.disponivel = False
    
livro3 = Livro('Extraordinario', ' R.J.Palacio', 2013)
print(f'Antes de emprestar: Livro disponível? {livro3.disponivel}')
livro3.emprestar()
print(f'Depois de emprestar: Livro disponível? {livro3.disponivel}')

#Adicione um método estático chamado verificar_disponibilidade à classe Livro que recebe um ano como parâmetro e retorna uma lista dos livros disponíveis publicados nesse ano.
@staticmethod
def verificar_disponibilidade(ano):
    livros_disponiveis = [livro for livro in Livro.livros if livro.anoo_piblicacao == ano and livro.disponivel]
    return livros_disponiveis

Livro.livro = [livro1, livro2, livro3]
#Crie um arquivo chamado biblioteca.py e importe a classe Livro neste arquivo.
#No arquivo biblioteca.py, empreste o livro chamando o método emprestar e imprima se o livro está disponível ou não após o empréstimo.
livro_biblioteca = Livro('As Vantagens de ser Invisivel', 'Stephen Chbosky', 1999)
print(f'Antes de emprestar (biblioteca): Livro disponível? {livro_biblioteca.disponivel}')
livro_biblioteca.emprestar()
print(f'Depois de emprestar (biblioteca): Livro disponível? {livro_biblioteca.disponivel}')

#No arquivo biblioteca.py, utilize o método estático verificar_disponibilidade para obter a lista de livros disponíveis publicados em um ano específico.
ano_especifico = 2009
livros_disponiveis_ano = Livro.verificar_disponibilidade(ano_especifico)
print(f'Livrps disponíveis e {ano_especifico}: {livros_disponiveis_ano}')

#Crie um arquivo chamado main.py, importe a classe Livro e, no arquivo main.py, instancie dois objetos da classe Livro e exiba a mensagem formatada utilizando o método str.
livro_main1 = Livro('Um Dia', 'David Nicholls', 2009)
livro_main2 = Livro('Extraordinario', ' R.J.Palacio', 2013)

print(livro_main1)
print(livro_main2)