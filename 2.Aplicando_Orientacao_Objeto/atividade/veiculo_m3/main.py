from atividade.veiculo_m3.carro import Carro
from atividade.veiculo_m3.moto import Moto

carro1 = Carro("Toyota", "Corolla", 4, "Preto")
carro2 = Carro("Honda", "Civic", 2, "Prata")
carro3 = Carro("Ford", "Fusion", 4, "Vermelho")

moto1 = Moto("Harley-Davidson", "Street 750", "Esportiva")
moto2 = Moto("Honda", "CB 500", "Casual")
moto3 = Moto("Yamaha", "MT-09", "Esportiva")

def main():
    print(carro1)
    print(carro2)
    print(carro3)

    print(moto1)
    print(moto2)
    print(moto3)
    
print(f"Carro 1: {carro1.marca} {carro1.modelo}, Cor: {carro1.cor}")
print(f"Carro 2: {carro2.marca} {carro2.modelo}, Cor: {carro2.cor}")
print(f"Carro 3: {carro3.marca} {carro3.modelo}, Cor: {carro3.cor}")
    
if __name__ == '__main__':
    main()