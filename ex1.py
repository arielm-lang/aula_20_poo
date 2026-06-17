class Pessoa:
    def __init__(self, nomeDigitado, idadeDigitada):
        self.nome = nomeDigitado
        self.idade = idadeDigitada

    def fazerAniversario(self):
        self.idade += 1
        #self.idade = self.idade

    def verificarIdade(self):
        if self.idade <18:
            print('Menor de idade')
        else:
            print('Maior de idade>')

pessoa1 = Pessoa('Ariel', 16)
pessoa1.apresentar()
pessoa1.fazerAniversario()
pessoa1.apresentar()

pessoa2 = Pessoa('Laila', 19)
pessoa2.apresentar()
pessoa2.fazerAniversario()
pessoa2.apresentar()