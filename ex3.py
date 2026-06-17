class ContaBancaria:
    def __init__(self, titularDigitado, saldoDigitado, valorDigitado):
        self.titular = titularDigitado
        self.saldo = saldoDigitado
        self.valor = valorDigitado

    def depositar (self, valor):
        self.saldo += valor
        print ('saldo realizado!')
        print('Saldo atual:', self.saldo)

    def sacar (self, valor):
        if valor > self.saldo:
            print ('voce nao pode sacar esse valor')
        else:
            self.saldo -= valor

        if self.saldo - valor <0:
            print('Saldo insuficiente para sacar! Saque não permitido!')
        else:
            self.saldo -= valor
            print('Saque realizado!!')
            print('Saldo atual', self.saldo)

conta1 = ContaBancaria("Maria", 1000, 1234)

conta1.depositar(50)

conta1.sacar(30)

conta1.sacar(150)