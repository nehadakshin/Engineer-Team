class Account:
    def __init__(self, account_id: int, name: str, initial_deposit: float) -> None:
        if initial_deposit < 0:
            raise ValueError("Initial deposit must be non-negative.")
        self.account_id = account_id
        self.name = name
        self._balance = initial_deposit
        self._initial_deposit = initial_deposit
        self._transactions = []
        self._holdings = {}

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self._balance += amount
        self._transactions.append({'type': 'deposit', 'amount': amount})

    def withdraw(self, amount: float) -> None:
        if amount > self._balance:
            raise ValueError("Insufficient funds for withdrawal.")
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")
        self._balance -= amount
        self._transactions.append({'type': 'withdraw', 'amount': amount})

    def buy_shares(self, symbol: str, quantity: int) -> None:
        price_per_share = get_share_price(symbol)
        total_cost = price_per_share * quantity
        if total_cost > self._balance:
            raise ValueError("Insufficient funds to buy shares.")
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        self._balance -= total_cost
        self._holdings[symbol] = self._holdings.get(symbol, 0) + quantity
        self._transactions.append({'type': 'buy', 'symbol': symbol, 'quantity': quantity, 'price_per_share': price_per_share})

    def sell_shares(self, symbol: str, quantity: int) -> None:
        if symbol not in self._holdings or self._holdings[symbol] < quantity:
            raise ValueError("Insufficient shares to sell.")
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")
        price_per_share = get_share_price(symbol)
        total_income = price_per_share * quantity
        self._balance += total_income
        self._holdings[symbol] -= quantity
        self._transactions.append({'type': 'sell', 'symbol': symbol, 'quantity': quantity, 'price_per_share': price_per_share})
        if self._holdings[symbol] == 0:
            del self._holdings[symbol]

    def calculate_portfolio_value(self) -> float:
        total_value = self._balance
        for symbol, quantity in self._holdings.items():
            total_value += get_share_price(symbol) * quantity
        return total_value

    def calculate_profit_or_loss(self) -> float:
        return self.calculate_portfolio_value() - self._initial_deposit

    def report_holdings(self) -> dict:
        return dict(self._holdings)

    def report_transactions(self) -> list:
        return list(self._transactions)

    def get_profit_loss_snapshot(self) -> float:
        return self.calculate_profit_or_loss()

def get_share_price(symbol: str) -> float:
    prices = {
        'AAPL': 150.0,
        'TSLA': 700.0,
        'GOOGL': 2800.0
    }
    return prices.get(symbol, 0.0)