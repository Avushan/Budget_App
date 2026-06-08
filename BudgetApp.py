class Category:
    def __init__(self, name):
        self.ledger = []
        self.name = name

    def deposit(self, amount, description=''):
        self.ledger.append({
            'amount': amount,
            'description': description
        })

    def withdraw(self, amount, description=""):
        if not self.check_funds(amount):
            return False

        self.ledger.append({
            "amount": -amount,
            "description": description
        })
        return True

    def get_balance(self):
        return sum(item['amount'] for item in self.ledger)

    def transfer(self, amount, category):
        if not self.check_funds(amount):
            return False

        self.withdraw(amount, f"Transfer to {category.name}")
        category.deposit(amount, f"Transfer from {self.name}")
        return True

    def check_funds(self, amount):
        return self.get_balance() >= amount

    def __str__(self):
        title = self.name.center(30, "*")
        output = title + "\n"

        for item in self.ledger:
            description = item["description"][:23]
            amount = f"{item['amount']:>7.2f}"
            output += f"{description:<23}{amount}\n"

        output += f"Total: {self.get_balance()}"
        return output


def create_spend_chart(categories):
    spent = []

    for category in categories:
        total = 0
        for item in category.ledger:
            if item["amount"] < 0:
                total += -item["amount"]
        spent.append(total)

    total_spent = sum(spent)

    percentages = []
    if total_spent == 0:
        percentages = [0] * len(categories)
    else:
        for amount in spent:
            percent = (amount / total_spent) * 100
            percentages.append(int(percent // 10) * 10)

    chart = "Percentage spent by category\n"

    for level in range(100, -1, -10):
        chart += f"{str(level).rjust(3)}|"
        for p in percentages:
            chart += " o " if p >= level else "   "
        chart += "\n"

    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"

    max_len = max(len(cat.name) for cat in categories)

    for i in range(max_len):
        chart += "     "
        for cat in categories:
            chart += cat.name[i] + "  " if i < len(cat.name) else "   "
        if i != max_len - 1:
            chart += "\n"

    return chart


def main():
    food = Category('Food')
    food.deposit(1000, 'initial deposit')
    food.withdraw(10.15, 'groceries')
    food.withdraw(15.89, 'restaurant')

    clothing = Category('Clothing')
    food.transfer(50, clothing)

    print(food)
    print(create_spend_chart([food, clothing]))


main()