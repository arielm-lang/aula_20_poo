class Loja:
    def __init__(self, nomeDigitado, precoDigitado, estoqueDigitado):
        self.nome = nomeDigitado
        self.preco = precoDigitado
        self.estoque = estoqueDigitado

    def adicionarEstoque(self, estoqueDigitado):
        self.estoque += estoqueDigitado

    def vender(self, quantidadeVendida):
        if quantidadeVendida > self.estoque:
            print(f'quantidade de estoque insuficiente {self.estoque}')
        else:
            self.estoque -+ quantidadeVendida
            print (f'o valor vendido foi: {self.preco * quantidadeVendida}')