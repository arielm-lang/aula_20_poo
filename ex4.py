class Loja:
    def __init__(self, nomeDigitado, precoDigitado, estoqueDigitado):
        self.nome = nomeDigitado
        self.preco = precoDigitado
        self.estoque = estoqueDigitado

    def adicionarEstoque(self, estoqueDigitado):
        self.estoque += estoqueDigitado
        print(f'Estoque atualizado: {self.estoque}')

    def vender(self, quantidadeVendida):
        if quantidadeVendida > self.estoque:
            print(f'Quantidade de estoque insuficiente. Estoque atual: {self.estoque}')
        else:
            self.estoque -= quantidadeVendida
            print(f'O valor vendido foi: R${self.preco * quantidadeVendida:.2f}')
            print(f'Estoque restante: {self.estoque}')

nome = input("Digite o nome do produto: ")
preco = float(input("Digite o preço do produto: "))
estoque = int(input("Digite a quantidade em estoque: "))

produto = Loja(nome, preco, estoque)

quantidade = int(input("Quantos produtos deseja vender? "))
produto.vender(quantidade)

adicionar = int(input("Quantos produtos deseja adicionar ao estoque? "))
produto.adicionarEstoque(adicionar)