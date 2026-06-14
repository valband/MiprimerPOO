class CuentaBancaria:
    def __init__(self, titular, numero_cuenta, saldo):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo

    # Método depositar
    def depositar(self, monto):
        self.saldo += monto
        print(f"Se depositaron ${monto:.2f}. Saldo actual: ${self.saldo:.2f}")

    # Método retirar
    def retirar(self, monto):
        if monto <= self.saldo:
            self.saldo -= monto
            print(f"Se retiraron ${monto:.2f}. Saldo actual: ${self.saldo:.2f}")
        else:
            print("Fondos insuficientes.")

# Creación de objetos
cuenta1 = CuentaBancaria("Vicente Alban", "0025030060", 700)
cuenta2 = CuentaBancaria("Pedro Trejo", "1205987400", 2000)

# Uso de los métodos
cuenta1.depositar(350)
cuenta1.retirar(175)

print()

cuenta2.depositar(150)
cuenta2.retirar(1000)
