class Aluno:
    def __init__(self, nomeDigitado, notaDigitada):
        self.nome = nomeDigitado
        self.nota = notaDigitada

    def mostrar_nota(self):
        print(f"Aluno: {self.nome}")
        print(f"Nota: {self.nota}")

    def verificar_aprovacao(self):
        if self.nota > 7:
            print(f"{self.nome} está aprovado.")
        else:
            print(f"{self.nome} está reprovado.")

nome = input("Digite o nome do aluno: ")
nota = float(input("Digite a nota do aluno: "))

aluno1 = Aluno(nome, nota)

aluno1.mostrar_nota()
aluno1.verificar_aprovacao()