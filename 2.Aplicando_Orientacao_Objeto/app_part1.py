from Modelos.Restaurante import Restaurante

restaurante_scalabrin =  Restaurante ('Scalabrin', 'Padaria')
restaurante_scalabrin.receber_avaliacao('Carlos Alberto', 5)
restaurante_scalabrin.receber_avaliacao('Marcos', 4)
restaurante_scalabrin.receber_avaliacao('Leticia', 3)
#restaurante_gulu = Restaurante ('Irmãos Constante', 'Fast Food')
#restaurante_fran = Restaurante ('Cantina da Fran', 'Caseira')

#restaurante_fran.alternar_estado()

def main():
    Restaurante.listar_restaurantes()

if __name__ == '__main__':
    main()