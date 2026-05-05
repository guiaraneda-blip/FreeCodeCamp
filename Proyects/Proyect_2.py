class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []

    def deposit(self, amount, description=''):
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self, amount, description=''):
        if self.check_funds(amount):
            self.ledger.append({'amount': -amount, 'description': description})
            return True
        return False

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if self.check_funds(amount):
            self.withdraw(amount, f'Transfer to {category.name}')
            category.deposit(amount, f'Transfer from {self.name}')
            return True
        return False

    def check_funds(self, amount):
        return amount <= self.get_balance()

    def __str__(self):
        title = self.name.center(30, '*') + '\n'
        items = ''
        for item in self.ledger:
            desc = item['description'][:23]
            amount = f"{item['amount']:.2f}"
            items += f"{desc:<23}{amount:>7}\n"
        total = f"Total: {self.get_balance():.2f}"
        return title + items + total


def create_spend_chart(categories):
    # Calcular retiros por categoría
    withdrawals = []
    for cat in categories:
        total = sum(-item['amount'] for item in cat.ledger if item['amount'] < 0)
        withdrawals.append(total)

    total_spent = sum(withdrawals)

    # Porcentajes redondeados hacia abajo al múltiplo de 10
    percentages = [int((w / total_spent) * 10) * 10 for w in withdrawals]

    # Construir gráfico
    chart = 'Percentage spent by category\n'

    for level in range(100, -1, -10):
        row = f"{level:>3}| "
        for pct in percentages:
            row += 'o  ' if pct >= level else '   '
        chart += row + '\n'

    # Línea horizontal
    chart += '    ' + '-' * (len(categories) * 3 + 1) + '\n'

    # Nombres verticales
    max_len = max(len(cat.name) for cat in categories)
    for i in range(max_len):
        row = '     '
        for cat in categories:
            row += (cat.name[i] + '  ') if i < len(cat.name) else '   '
        chart += row + '\n'

    return chart.rstrip('\n')