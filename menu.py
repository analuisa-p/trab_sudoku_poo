from tabuleiro import Tabuleiro
import sys

class Menu:
    def __init__(self):
        self.tabuleiro=Tabuleiro()
        self.escolhas={
            "1": self.jogar,
            "2": self.sair
        }

    def mostrar_menu(self):
        print("""\
        1- Jogar
        2 - Sair""")

    def jogar(self):
        print("Para encerrar o jogo digite 'sair' em qualquer campo de entrada")
        while True:
            self.tabuleiro.gerarTab()
            linha=input("Insira a linha (0-8): ")
            if linha.lower()=="sair":
                print("Saindo...")
                break
            lin=int(linha)
            coluna=input("Insira a coluna (0-8): ")
            if coluna.lower()=="sair":
                print("Saindo...")
                break
            col=int(coluna)
            numero=input("Insira o número (1-9): ")
            if numero.lower()=="sair":
                print("Saindo...")
                break
            num=int(numero)


            if not self.tabuleiro.validar(num, lin, col):
                print("Movimento Inválido, tente novamente!")
                continue
            self.tabuleiro.tabuleiro[lin][col] = num

    def sair(self):
        print("Obrigado por utilizar nosso programa!")
        sys.exit()

    def rodar(self):
        while True:
            self.mostrar_menu()
            escolha = input("Escolha uma opção: ")
            acao = self.escolhas.get(escolha)

            if acao:
                acao()
            else:
                print("Escolha inválida!")

if __name__ == "__main__":
    Menu().rodar()