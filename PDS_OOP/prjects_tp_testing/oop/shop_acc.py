class ShopWallet:
    def __init__(self, branch_name, balance):
        self.branch_name = branch_name
        self.balance = balance
        self.transaction_count = 0

    def record_transaction(self, amount):
        self.balance += amount
        self.transaction_count += 1
        return self.balance

    def summary(self):
        khr_balance = self.balance * 4000
        print(f"Branch: {self.branch_name}")
        print(f"Transactions: {self.transaction_count}")
        print(f"Balance (USD): ${self.balance:}")
        print(f"Balance (KHR): {khr_balance:} K")
