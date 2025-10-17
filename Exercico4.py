from abc import ABC, abstractmethod

# Interface base
class Cibernetico(ABC):
    @abstractmethod
    def realizar_hack(self):
        pass


# Classe de composição
class Implante:
    def __init__(self, custo: int, funcao: str):
        self.custo = custo
        self.funcao = funcao


# Classe que herda da interface
class NetRunner(Cibernetico):
    def __init__(self, nome: str, implante: Implante):
        self.nome = nome
        self.implante = implante

    def realizar_hack(self):
        print(f"{self.nome} realiza um hack usando o implante de {self.implante.funcao}!")


# Classe de agregação
class Faccao:
    def __init__(self, nome: str):
        self.nome = nome
        self.membros = []

    def adicionar_membro(self, membro: Cibernetico):
        self.membros.append(membro)

    def executar_hacks(self):
        print(f"\nFacção {self.nome} iniciou ataque cibernético!")
        for membro in self.membros:
            membro.realizar_hack()


# --- Teste ---
impl1 = Implante(5000, "visão térmica")
impl2 = Implante(8000, "invasão remota")

runner1 = NetRunner("V", impl1)
runner2 = NetRunner("Lucy", impl2)

faccao = Faccao("NetRunners Underground")
faccao.adicionar_membro(runner1)
faccao.adicionar_membro(runner2)
faccao.executar_hacks()