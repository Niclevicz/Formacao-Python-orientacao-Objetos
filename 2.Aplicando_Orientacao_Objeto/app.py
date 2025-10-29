from Modelos.Restaurante import Restaurante
from Modelos.cardapio.bebida import Bebida
from Modelos.cardapio.prato import Prato

restaurante_scalabrin =  Restaurante ('Scalabrin', 'Padaria')
bebida_suco = Bebida('Suco de Melancia', 12.0, 'grande')
bebida_suco.aplicar_desconto()
prato_paozinho = Prato ('Pãozinho Sovado', 7.0, 'sovado com amor')
prato_paozinho.aplicar_desconto()
restaurante_scalabrin.adicionar_no_cardapio(bebida_suco)
restaurante_scalabrin.adicionar_no_cardapio(prato_paozinho)

def main():
    restaurante_scalabrin.exibir_cardapio
    
if __name__ == '__main__':
    main()
