import unittest
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):

    def setUp(self):
        self.account = Account(1, "Test User", 1000.0)

    def test_initial_deposit_negative(self):
        with self.assertRaises(ValueError):
            Account(2, "Negative Test", -100.0)

    def test_deposit_positive(self):
        self.account.deposit(500.0)
        self.assertEqual(self.account._balance, 1500.0)
        self.assertEqual(len(self.account._transactions), 1)

    def test_deposit_negative(self):
        with self.assertRaises(ValueError):
            self.account.deposit(-100.0)

    def test_withdraw_sufficient_funds(self):
        self.account.withdraw(200.0)
        self.assertEqual(self.account._balance, 800.0)
        self.assertEqual(len(self.account._transactions), 1)

    def test_withdraw_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(2000.0)

    def test_withdraw_negative_amount(self):
        with self.assertRaises(ValueError):
            self.account.withdraw(-100.0)

    def test_buy_shares_sufficient_funds(self):
        self.account.buy_shares('AAPL', 5)
        self.assertEqual(self.account._balance, 250.0)
        self.assertEqual(self.account._holdings.get('AAPL'), 5)

    def test_buy_shares_insufficient_funds(self):
        with self.assertRaises(ValueError):
            self.account.buy_shares('AAPL', 100)

    def test_buy_shares_negative_quantity(self):
        with self.assertRaises(ValueError):
            self.account.buy_shares('AAPL', -5)

    def test_sell_shares_sufficient_shares(self):
        self.account.buy_shares('AAPL', 5)
        self.account.sell_shares('AAPL', 3)
        self.assertEqual(self.account._holdings.get('AAPL'), 2)

    def test_sell_shares_insufficient_shares(self):
        with self.assertRaises(ValueError):
            self.account.sell_shares('AAPL', 5)

    def test_sell_shares_negative_quantity(self):
        with self.assertRaises(ValueError):
            self.account.sell_shares('AAPL', -3)

    def test_calculate_portfolio_value(self):
        self.account.buy_shares('AAPL', 5)
        self.assertEqual(self.account.calculate_portfolio_value(), 1000.0)

    def test_calculate_profit_or_loss(self):
        self.account.buy_shares('AAPL', 5)
        self.assertEqual(self.account.calculate_profit_or_loss(), 0.0)

    def test_report_holdings(self):
        self.account.buy_shares('AAPL', 5)
        holdings = self.account.report_holdings()
        self.assertEqual(holdings['AAPL'], 5)
        self.assertEqual(len(holdings), 1)

    def test_report_transactions(self):
        self.account.deposit(500.0)
        transactions = self.account.report_transactions()
        self.assertEqual(len(transactions), 1)
        self.assertEqual(transactions[0]['type'], 'deposit')

    def test_get_profit_loss_snapshot(self):
        self.account.deposit(500.0)
        self.assertEqual(self.account.get_profit_loss_snapshot(), 500.0)

if __name__ == '__main__':
    unittest.main()