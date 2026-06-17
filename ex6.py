class Celular:
    def __init__(self, marca, modelo, bateria):
        self.marca = marca
        self.modelo = modelo
        self.bateria = bateria

    def ligar(self):
        if self.bateria >= 10:
            self.bateria -= 10
        else:
            self.bateria = 0
        print(f"Bateria atual: {self.bateria}%")

    def carregar(self):
        if self.bateria <= 90:
            self.bateria += 10
        else:
            self.bateria = 100
        print(f"Bateria atual: {self.bateria}%")


# Programa principal
marca = input("Digite a marca do celular: ")
modelo = input("Digite o modelo do celular: ")
bateria = int(input("Digite a porcentagem da bateria: "))

celular1 = Celular(marca, modelo, bateria)

celular1.ligar()      # descarrega 10%
celular1.carregar()   # carrega 10%