import csv
from jogo import Jogo

class Catalogo:
    def __init__(self):
        self.jogos = []
        self.favoritos = []

#===============================================================================================#

    def filtrar_por_nome(self, termo):
        termo = self._normalizar(termo)
        return [jogo for jogo in self.jogos
                if termo in self._normalizar(jogo.titulo)]

    def filtrar_por_plataforma(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos
                if any(termo in self._normalizar(plataforma)
                    for plataforma in jogo.plataforma)]

    def filtrar_por_classificacao(self, termo):
        return [jogo for jogo in self.jogos
                if jogo.classificacao == termo]

    def filtrar_por_ano(self, ano):
        return[jogo for jogo in self.jogos
               if jogo.ano == ano]

    def filtrar_por_genero(self, termo):
        termo = self._normalizar(termo)

        return [jogo for jogo in self.jogos
                if termo in self._normalizar(jogo.genero)]
