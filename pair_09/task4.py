class Wallet:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Поповнення:", amount)
        else:
            print("Помилка: сума повинна бути більшою за нуль.")

    def withdraw(self, amount):
        if amount <= 0:
            print("Помилка: сума повинна бути більшою за нуль.")
        elif amount > self.balance:
            print("Помилка: недостатньо коштів для", amount)
        else:
            self.balance -= amount
            print("Знято:", amount)

    def info(self):
        print(self.owner, ": баланс", self.balance)


wallet1 = Wallet("Ivan", 1000)
wallet2 = Wallet("Olha", 700)


wallet1.info()
wallet1.deposit(500)
wallet1.withdraw(300)
wallet1.withdraw(2000)


wallet2.info()
wallet2.withdraw(200)
wallet2.deposit(100)

print("Після всіх операцій:")

wallet1.info()
wallet2.info()
