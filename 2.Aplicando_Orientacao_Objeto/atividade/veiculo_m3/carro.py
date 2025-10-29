from atividade.veiculo_m3.veiculo import Veiculo

class Carro (Veiculo):
    def __init__ (self, marca, modelo, portas):
        super().__init__(marca, modelo)
        self.portas = portas
    
def __str__ (self):
    status = 'ligado' if self._ligado else 'desligado'
    return f'{self.marca} {self.modelo} - Portas: {self.portas} - Status: {status}'

class Carrolig(Veiculo):
    def __init__( self, marca, modelo, cor):
        super().__init__(marca, modelo)
        self.cor = cor
        
    def ligar(self):
        print(f'o carro{self.modelo} está ligado')