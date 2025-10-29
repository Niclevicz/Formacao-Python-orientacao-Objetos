from atividade.banco_m3.banco import Banco
from atividade.banco_m3.agencia import Agencia

cliente =  Banco ('Carlos', 'Brasil')
agencia = Agencia (223)

def main():
    print(cliente)
    print(agencia)
   
    
if __name__ == '__main__':
    main()