class BranchWallet:

  def __init__(self, branch_name, exchange_rate=4100):
    self.branch_name = branch_name
    self.exchange_rate = exchange_rate
    self.balance_usd = 0.0
    self.transactions = []

  def add_sale(self, item, amount_usd):
    self.balance_usd += amount_usd
    self.transactions.append(f'SALE: {item} (+${amount_usd:.2f})')

  def add_expense(self, reason, amount_usd):
    if amount_usd > self.balance_usd:
      print(f'[{self.branch_name}] Insufficient funds for {reason}!')
      return
    self.balance_usd -= amount_usd
    self.transactions.append(f'EXPENSE: {reason} (-${amount_usd:.2f})')

  def print_report(self):
    balance_khr = self.balance_usd * self.exchange_rate
    print(f'\n=== {self.branch_name} Summary ===')
    for t in self.transactions:
      print(' -', t)
    print(f'Net Balance: ${self.balance_usd:.2f} ({balance_khr:,.0f} KHR)')


# Example Usage
pp_branch = BranchWallet('Phnom Penh Central')
pp_branch.add_sale('Laptop', 650.00)
pp_branch.add_sale('Mouse', 25.00)
pp_branch.add_expense('Electricity Bill', 120.00)
pp_branch.print_report()
