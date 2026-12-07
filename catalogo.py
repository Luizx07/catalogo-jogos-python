import csv
from difflib import SequenceMatcher
from difflib import SequenceMatcher
import re
import requests
import os
from dotenv import load_dotenv
from jogo import Jogo
import jogo

class Catalogo:
    def __init__(self):
        self.jogos = []
        self.favoritos = []
        self.imagens = {}
#===============================================================================================#
    @staticmethod
    def _normalizar(texto):
        return texto.strip().lower()

    def verificar_duplicidade(self, jogo):
        if not isinstance(jogo, Jogo):
            raise TypeError("É necessário informar um objeto da classe Jogo.")

        for cadastrado in self.jogos:
            if (
                self._normalizar(cadastrado.titulo) == self._normalizar(jogo.titulo) and
                self._normalizar(cadastrado.desenvolvedora) == self._normalizar(jogo.desenvolvedora) and
                cadastrado.ano == jogo.ano
            ):
                return True

        return False

    def adicionar_jogo(self, jogo):
        #Validação
        if not isinstance(jogo, Jogo):
            raise TypeError("É necessário informar um objeto da classe Jogo")

        if self.verificar_duplicidade(jogo):
            print(f"Cadastro do jogo {jogo}, não realizado")
            return False

        self.jogos.append(jogo)
        print(f"O jogo {jogo.titulo} foi adicionado ao catalogo!")
        return True
    
    def remover_jogo(self, jogo):
        # Validando o tipo do objeto
        if not isinstance(jogo, Jogo):
            raise TypeError("É necessário informar um objeto da classe Jogo")

        # Verificando se o jogo existe no catálogo
        if jogo not in self.jogos:
            print(f"O jogo {jogo.titulo} não foi encontrado no catálogo.")
            return False

        # Removendo dos favoritos, caso esteja favoritado
        if jogo in self.favoritos:
            self.favoritos.remove(jogo)

        # Removendo da lista de jogos
        self.jogos.remove(jogo)

        print(f"O jogo {jogo.titulo} foi removido do catálogo!")
        return True

    def favoritar(self, jogo):
        if jogo not in self.jogos or jogo in self.favoritos:
            return False
        self.favoritos.append(jogo)
        return True

    def desfavoritar_jogo(self, jogo):
        if jogo not in self.favoritos:
            return False
        self.favoritos.remove(jogo)
        return True

    def listar_favoritos(self):
        for jogo in self.favoritos:
            print(jogo)
#===============================================================================================#

    def listar_jogos(self):
        for jogo in self.jogos:
            print(jogo)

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

#===============================================================================================#
    # Exportar o csv
    def exportar_csv(self, caminho):
        with open(caminho, "w", encoding="utf-8", newline="") as arquivo:
            escrever = csv.writer(arquivo)
            cabecalho = ["titulo", "desenvolvedora", "genero", "ano", "preco", "plataforma", "classificacao", "modo", "favorito"]
            escrever.writerow(cabecalho)

            for jogo in self.jogos:
                if jogo in self.favoritos:
                    favorito = 1
                else:
                    favorito = 0

                dados = [jogo.titulo,
                         jogo.desenvolvedora,
                         jogo.genero,
                         jogo.ano,
                         jogo.preco,
                         ", ".join(jogo.plataforma),
                         jogo.classificacao,
                         jogo.modo,
                         favorito]
                escrever.writerow(dados)

    def importar_csv(self, caminho):
        with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
            ler = csv.DictReader(arquivo)

            for linha in ler:
                titulo = linha["titulo"]
                desenvolvedora = linha["desenvolvedora"]
                genero = linha["genero"]
                ano = int(linha["ano"])
                preco = float(linha["preco"])
                plataforma = linha["plataforma"].split(", ")
                classificacao = int(linha["classificacao"])
                modo = linha["modo"]
                favorito = int(linha.get("favorito", "0"))

                jogo = Jogo(titulo, desenvolvedora, genero, ano, preco, plataforma, classificacao, modo)
                adicionar = self.adicionar_jogo(jogo)

                if adicionar is not False:
                    if favorito == 1:
                        self.favoritos.append(jogo)
