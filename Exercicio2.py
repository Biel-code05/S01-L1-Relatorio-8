from abc import ABC, abstractmethod

class Heroi(ABC):
    def __init__(self, nome: str, funcao: str):
        self.nome = nome
        self.funcao = funcao

    @abstractmethod
    def usar_ultimate(self):
        pass


class Tanque(Heroi):
    def usar_ultimate(self):
        print(f"{self.nome} (Tanque): ativa um escudo impenetrável!")


class Dano(Heroi):
    def usar_ultimate(self):
        print(f"{self.nome} (Dano): dispara um ataque devastador!")


# --- Teste ---
time = [
    Tanque("Reinhardt", "Tanque"),
    Dano("Soldier 76", "Dano")
]

for heroi in time:
    heroi.usar_ultimate()