class Veiculo:
    veiculo = []
    
    def __init__(self, marca, modelo):
        self._marca = marca
        self._modelo = modelo
        self._ligado = False
                
def __str__(self): 
    status = 'ligado' if self._ligado else 'desligado'
    return f'{self.marca} {self.modelo} - Status {status}'

from abc import ABC, classmethod, abstractmethod

class Veiculo(ABC):
    
    def __init__ (self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        
    @abstractmethod
    def ligar (self): 
        pass
    