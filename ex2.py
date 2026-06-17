class Carro:
    def __init__(self, marcaDigitado, modeloDigitado, velocidadeDigitado):
        self.marca = marcaDigitado
        self.modelo = modeloDigitado
        self.velocidade = velocidadeDigitado

    def acelerar(self):
        self.velocidade += 100

    def frear(self):
        self.velocidade = 0

    def exibirvelocidade(self):
        print(f'Velocidade atual {self.velocidade} Km/h')

civic = Carro('Honda', 'Civic', 100)
civic.exibirvelocidade()
civic.acelerar()
civic.exibirvelocidade()
civic.acelerar()
civic.exibirvelocidade()