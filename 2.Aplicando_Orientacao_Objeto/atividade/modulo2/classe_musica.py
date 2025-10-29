class Musica:
    
    def __int__(self, nome= '', artista='', duracao=0):
        self.nome = nome
        self.artista = artista
        self.duracao = int
        
    def __str__(self):
        return f'{self.nome} | {self.artista} | {self.duracao}' 
    
        
        
musica1 = Musica('Moment', 'Lee Chagmin', 242)
musica2 = Musica('Please Dont Cry','DAVICHI', 235)
musica3 = Musica('IF I', 'Baek JiYoung', 221)


