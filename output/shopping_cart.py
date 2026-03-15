from datetime import datetime
from uuid import uuid4


# Assuming these functions are provided externally
def get_item_price(sku):
    # This is a placeholder for the actual implementation
    pass

def get_available_stock(sku):
    # This is a placeholder for the actual implementation
    pass

class Order:
    def __init__(self, order_id, items_snapshot, total_discounts, total_taxes, total_price):
        self.order_id = order_id
        self.timestamp = datetime.now()
        self.items_snapshot = items_snapshot
        self.total_discounts = total_discounts
        self.total_taxes = total_taxes
        self.total_price = total_price
        self.status = "PENDING"

    def update_status(self, new_status):
        self.status = new_status


class ShoppingCart:
    def __init__(self, cart_id, tax_rate):
        self.cart_id = cart_id
        self.items = {}
        self.discounts = []
        self.tax_rate = tax_rate
        self.orders = []

    def add_item(self, sku, quantity):
        stock = get_available_stock(sku)
        if stock < quantity:
            return False
        current_quantity = self.items.get(sku, 0)
        self.items[sku] = current_quantity + quantity
        return True

    def update_item_quantity(self, sku, quantity):
        stock = get_available_stock(sku)
        if stock < quantity:
            return False
        self.items[sku] = quantity
        return True

    def remove_item(self, sku):
        if sku in self.items:
            del self.items[sku]
            return True
        return False

    def apply_discount(self, discount):
        self.discounts.append(discount)

    def calculate_subtotal(self):
        subtotal = 0.0
        for sku, quantity in self.items.items():
            price = get_item_price(sku)
            subtotal += price * quantity
        return subtotal

    def calculate_discounts(self):
        total_discount = 0.0
        subtotal = self.calculate_subtotal()
        for discount in self.discounts:
            if discount['type'] == 'percentage':
                total_discount += subtotal * (discount['value'] / 100)
            elif discount['type'] == 'fixed':
                total_discount += discount['value']
            # Ensure discounts never make total negative
            if subtotal - total_discount < 0:
                total_discount = subtotal
        return total_discount

    def calculate_taxes(self):
        subtotal = self.calculate_subtotal()
        discounts = self.calculate_discounts()
        taxable_amount = subtotal - discounts
        taxes = taxable_amount * (self.tax_rate / 100)
        return round(taxes, 2)

    def validate_inventory(self):
        for sku, quantity in self.items.items():
            if get_available_stock(sku) < quantity:
                return False
        return True

    def proceed_to_checkout(self):
        if not self.validate_inventory():
            return "Insufficient inventory for checkout."

        subtotal = self.calculate_subtotal()
        total_discounts = self.calculate_discounts()
        total_taxes = self.calculate_taxes()
        final_total = subtotal - total_discounts + total_taxes

        order_id = str(uuid4())
        order = Order(order_id, self.items.copy(), total_discounts, total_taxes, final_total)
        self.orders.append(order)

        # Decrement inventory only after successful checkout
        for sku, quantity in self.items.items():
            # This assumes there is a function to decrement stock externally
            # decrement_stock(sku, quantity)
            pass

        self.items.clear()
        self.discounts.clear()
        return f"Order {order_id} placed successfully. Total: {final_total}"

    def view_order_history(self):
        return [{
            'order_id': order.order_id,
            'timestamp': order.timestamp,
            'items_snapshot': order.items_snapshot,
            'total_discounts': order.total_discounts,
            'total_taxes': order.total_taxes,
            'total_price': order.total_price,
            'status': order.status
        } for order in self.orders]