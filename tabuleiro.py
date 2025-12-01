class Tabuleiro:
    def __init__(self):
        self.tabuleiro= [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9] ]

    def gerarTab(self):
        for i in range(9):
            if i % 3 == 0 and i != 0:
                print("-" * 21)
            for j in range(9):
                if j % 3 == 0 and j !=0:
                    print("|", end=" ")
                valor=self.tabuleiro[i][j]
                if valor !=0:
                    print(valor, end=" ")
                if valor == 0:
                    print(".", end=" ")
            print()

    def validar(self, num, lin, col):
        if num in self.tabuleiro[lin]:
            return False
        
        for i in range(9):
            if self.tabuleiro[i][col] == num:
                return False
            
        bloco1= (lin // 3) * 3
        bloco2= (col // 3) * 3
        for i in range(3):
            for j in range(3):
                if self.tabuleiro[bloco1 + i][bloco2 + j] == num:
                    return False
        return True