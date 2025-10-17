class ArmaCorpoACorpo:
    def __init__(self, nome: str, dano: int):
        self.nome = nome
        self.dano = dano

    def __str__(self):
        return f"Arma: {self.nome} (Dano: {self.dano})"


class PhantomThieves:
    def __init__(self, nome: str, arma: str):
        self.nome = nome
        self.arma = arma

    def __str__(self):
        return f"{self.nome} com {self.arma}"


class Joker:
    def __init__(self, arma_nome: str, dano: int, equipe=None):
        self.arma = ArmaCorpoACorpo(arma_nome, dano)
        self.equipe = equipe if equipe else []

    def adicionar_membro(self, membro: PhantomThieves):
        self.equipe.append(membro)

    def mostrar_equipe(self):
        print(f"Joker empunha {self.arma}")
        print("Equipe Phantom Thieves:")
        for membro in self.equipe:
            print(f"- {membro}")


# --- Teste ---
joker = Joker("Faca", 50)
joker.adicionar_membro(PhantomThieves("Skull", "Cano de Ferro"))
joker.adicionar_membro(PhantomThieves("Panther", "Chicote"))
joker.mostrar_equipe()