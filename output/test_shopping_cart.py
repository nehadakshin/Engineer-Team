import unittest
from unittest.mock import patch, MagicMock
from shopping_cart import ShoppingCart, Order, get_item_price, get_available_stock

class TestShoppingCart(unittest.TestCase):

    def setUp(self):
        self.cart = ShoppingCart(cart_id="test_cart", tax_rate=10)

    @patch('shopping_cart.get_available_stock')
    def test_add_item_success(self, mock_get_stock):
        mock_get_stock.return_value = 10
        result = self.cart.add_item('item_sku', 5)
        self.assertTrue(result)
        self.assertEqual(self.cart.items['item_sku'], 5)

    @patch('shopping_cart.get_available_stock')
    def test_add_item_fail_due_to_stock(self, mock_get_stock):
        mock_get_stock.return_value = 3
        result = self.cart.add_item('item_sku', 5)
        self.assertFalse(result)
        self.assertNotIn('item_sku', self.cart.items)

    @patch('shopping_cart.get_available_stock')
    def test_update_item_quantity_success(self, mock_get_stock):
        mock_get_stock.return_value = 10
        self.cart.add_item('item_sku', 5)
        result = self.cart.update_item_quantity('item_sku', 7)
        self.assertTrue(result)
        self.assertEqual(self.cart.items['item_sku'], 7)

    @patch('shopping_cart.get_available_stock')
    def test_update_item_quantity_fail_due_to_stock(self, mock_get_stock):
        mock_get_stock.return_value = 5
        self.cart.add_item('item_sku', 5)
        result = self.cart.update_item_quantity('item_sku', 7)
        self.assertFalse(result)
        self.assertEqual(self.cart.items['item_sku'], 5)

    def test_remove_item(self):
        self.cart.items['item_sku'] = 5
        result = self.cart.remove_item('item_sku')
        self.assertTrue(result)
        self.assertNotIn('item_sku', self.cart.items)

    def test_remove_item_not_exist(self):
        result = self.cart.remove_item('non_existent_sku')
        self.assertFalse(result)

    @patch('shopping_cart.get_item_price')
    def test_calculate_subtotal(self, mock_get_price):
        self.cart.items = {'item_sku': 5}
        mock_get_price.return_value = 10
        subtotal = self.cart.calculate_subtotal()
        self.assertEqual(subtotal, 50)

    def test_apply_discount(self):
        discount = {'type': 'percentage', 'value': 10}
        self.cart.apply_discount(discount)
        self.assertEqual(self.cart.discounts, [discount])

    @patch('shopping_cart.get_item_price')
    def test_calculate_discounts(self, mock_get_price):
        self.cart.items = {'item_sku': 5}
        mock_get_price.return_value = 10
        discount = {'type': 'percentage', 'value': 10}
        self.cart.apply_discount(discount)
        total_discount = self.cart.calculate_discounts()
        self.assertEqual(total_discount, 5)

    @patch('shopping_cart.get_item_price')
    def test_calculate_taxes(self, mock_get_price):
        self.cart.items = {'item_sku': 5}
        mock_get_price.return_value = 10
        tax = self.cart.calculate_taxes()
        self.assertEqual(tax, 5)

    @patch('shopping_cart.get_available_stock')
    def test_validate_inventory(self, mock_get_stock):
        self.cart.items = {'item_sku': 5}
        mock_get_stock.return_value = 5
        self.assertTrue(self.cart.validate_inventory())

    @patch('shopping_cart.get_available_stock')
    def test_validate_inventory_fail(self, mock_get_stock):
        self.cart.items = {'item_sku': 5}
        mock_get_stock.return_value = 3
        self.assertFalse(self.cart.validate_inventory())

    @patch('shopping_cart.get_available_stock')
    @patch('shopping_cart.get_item_price')
    def test_proceed_to_checkout(self, mock_get_price, mock_get_stock):
        self.cart.items = {'item_sku': 5}
        mock_get_stock.return_value = 5
        mock_get_price.return_value = 10
        message = self.cart.proceed_to_checkout()
        self.assertIn('Order', message)
        self.assertEqual(len(self.cart.items), 0)
        self.assertEqual(len(self.cart.orders), 1)

    def test_view_order_history(self):
        order = Order(order_id='1', items_snapshot={}, total_discounts=0, total_taxes=0, total_price=0)
        self.cart.orders.append(order)
        history = self.cart.view_order_history()
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]['order_id'], '1')

if __name__ == '__main__':
    unittest.main()