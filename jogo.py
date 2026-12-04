
lista_plataformas = ["PC", "PlayStation", "Xbox", "Nintendo Switch", "Mobile"]

lista_classificacoes = [0, 10, 12, 14, 16, 18]

class Jogo:

    def __init__(self, titulo, desenvolvedora, genero, ano, preco, plataforma, classificacao, modo):
        self._titulo = self._validar_string(titulo, "Título")
        self._desenvolvedora = self._validar_string(desenvolvedora, "Desenvolvedora")
        self._genero = self._validar_string(genero, "Gênero")
        self._ano = self._validar_int(ano, "Ano")
        self._preco = self._validar_float(preco, "Preço")
        self._plataforma = self._validar_lista(plataforma, "Plataforma", lista_plataformas)
        self._classificacao = self._validar_lista(classificacao, "Classificação", lista_classificacoes)
        self._modo = self._validar_string(modo, "Modo de Jogo")

#===============================================#
# Validação

    @staticmethod
    def _validar_string(valor, nome_atributo):
        if not isinstance(valor, str) or not valor.strip():     
            raise ValueError(f"{nome_atributo} deve ser uma string não vazia.")
        return valor.strip()

    @staticmethod   
    def _validar_int(valor, nome_atributo):
        if type(valor) is not int or valor < 0:
            raise ValueError(f"{nome_atributo} deve ser um inteiro não negativo.")
        return valor

    @staticmethod
    def _validar_float(valor, nome_atributo):
        if type(valor) is not float or valor < 0:
            raise ValueError(f"{nome_atributo} deve ser um float não negativo.")
        return valor       

    @staticmethod
    def _validar_lista(valor, nome_atributo, lista):
        if lista == lista_plataformas:
            if not isinstance(valor, list) or not valor:
                raise ValueError(f"{nome_atributo} deve ser uma lista não vazia.")
            for item in valor:
                if item not in lista:
                    raise ValueError(f"{nome_atributo} contém um item inválido: {item}.")
        else:
            if valor not in lista:
                raise ValueError(f"{nome_atributo} inválida: {valor}.")
        return valor
#===============================================#
# Propiedades internas(@property) 
    @property
    def titulo(self):
        return self._titulo

    @property
    def desenvolvedora(self):
        return self._desenvolvedora

    @property
    def genero(self):
        return self._genero

    @property
    def ano(self):
        return self._ano

    @property
    def preco(self):
        return self._preco

    @property
    def plataforma(self):
        return self._plataforma

    @property
    def classificacao(self):
        return self._classificacao

    @property
    def modo(self):
        return self._modo
#===============================================#

    def __str__(self):
        return (f"Título: {self.titulo}\n"
                f"Desenvolvedora: {self.desenvolvedora}\n"
                f"Gênero: {self.genero}\n"
                f"Ano: {self.ano}\n"
                f"Preço: R${self.preco:.2f}\n"
                f"Plataforma(s): {', '.join(self.plataforma)}\n"
                f"Classificação: {'Livre' if self.classificacao == 0 else f'{self.classificacao} anos'}\n"
                f"Modo de Jogo: {self.modo}")

    def mostrar_titulo(self):
        print(f"Título: {self.titulo}")

    def mostrar_desenvolvedora(self):
        print(f"Desenvolvedora: {self.desenvolvedora}")

    def mostrar_genero(self):
        print(f"Gênero: {self.genero}")

    def mostrar_ano(self):
        print(f"Ano: {self.ano}")

    def mostrar_preco(self):
        print(f"Preço: R${self.preco:.2f}")

    def mostrar_plataforma(self):
        print(f"Plataforma(s): {', '.join(self.plataforma)}")

    def mostrar_classificacao(self):
        if self.classificacao == 0:
            print("Classificação: Livre")
        else:
            print(f"Classificação: {self.classificacao} anos")
        
    def mostrar_modo(self):
        print(f"Modo de Jogo: {self.modo}")

    def mostrar_detalhes(self):
            print(f"Título: {self.titulo}")
            print(f"Desenvolvedora: {self.desenvolvedora}")
            print(f"Gênero: {self.genero}")
            print(f"Ano: {self.ano}")
            print(f"Preço: R${self.preco:.2f}")
            print(f"Plataforma(s): {', '.join(self.plataforma)}")
            print(f"Classificação: {'Livre' if self.classificacao == 0 else f'{self.classificacao} anos'}")
            print(f"Modo de Jogo: {self.modo}")

#===============================================#
#========Funções para atualizar os dados========#
    
    ## Alterando o nome da música
    def alterar_titulo(self, novo_titulo):
        self._titulo = self._validar_string(novo_titulo, "Título")
        print(f"O título foi alterado para: {self.titulo}")

    ## Alterando a desenvolvedora
    def alterar_desenvolvedora(self, nova_desenvolvedora):
        self._desenvolvedora = self._validar_string(nova_desenvolvedora, "Desenvolvedora")
        print(f"A desenvolvedora foi alterada para: {self.desenvolvedora}")

    ## Alterando o gênero
    def alterar_genero(self, novo_genero):
        self._genero = self._validar_string(novo_genero, "Gênero")
        print(f"O gênero foi alterado para: {self.genero}")

    ## Alterando o ano
    def alterar_ano(self, novo_ano):
        self._ano = self._validar_int(novo_ano, "Ano")
        print(f"O ano foi alterado para: {self.ano}")

    ## Alterando o preço
    def alterar_preco(self, novo_preco):  
        self._preco = self._validar_float(novo_preco, "Preço")
        print(f"O preço foi alterado para: R${self.preco:.2f}")

    ## Alterando a plataforma
    def alterar_plataforma(self, nova_plataforma):
        self._plataforma = self._validar_lista(nova_plataforma, "Plataforma", lista_plataformas)
        print(f"A plataforma foi alterada para: {', '.join(self.plataforma)}")

    ## Alterando a classificação
    def alterar_classificacao(self, nova_classificacao):
        self._classificacao = self._validar_lista(nova_classificacao, "Classificação", lista_classificacoes)
        if self.classificacao == 0:
            print("A classificação foi alterada para: Livre")
        else:
            print(f"A classificação foi alterada para: {self.classificacao} anos")

    ## Alterando o modo de jogo
    def alterar_modo(self, novo_modo):
        self._modo = self._validar_string(novo_modo, "Modo de Jogo")
        print(f"O modo de jogo foi alterado para: {self.modo}")