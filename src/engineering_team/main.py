#!/usr/bin/env python
import sys
import warnings
import os
from datetime import datetime

from engineering_team.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Create output directory if it doesn't exist
os.makedirs('output', exist_ok=True)

requirements = """
A simple shopping cart and checkout system for an e‑commerce platform.

The system should allow users to:
- Create a cart, add items to the cart, update quantities, and remove items.
- Apply percentage and fixed-amount discounts (e.g. 10% off, $5 off), with clear rules for how multiple discounts combine.
- Calculate taxes based on a configurable tax rate (e.g. 8.25%) applied to the taxable subtotal after discounts.
- Validate inventory before adding items or increasing quantities in the cart, preventing users from adding more units than are available in stock.
- Proceed to checkout, creating an order that captures a snapshot of the cart items, prices, discounts, taxes, and final total.
- View an order history including past orders, their statuses (e.g. PENDING, PAID, CANCELLED), and basic audit information such as timestamps.

Business rules:
- The system must prevent checkout if any item in the cart no longer has sufficient inventory.
- Inventory should be decremented only when an order is successfully checked out (not when items are merely added to the cart).
- Taxes must always be computed using the current tax rate and must be reproducible for auditing (rounding rules should be consistent).
- Discounts should never cause the total to become negative.
- The system should have a clear separation between the “shopping cart” state and the “order history” state.

The system has access to a function get_item_price(sku) which returns the current price of an item by SKU, and a function get_available_stock(sku) which returns the number of units currently in stock.
"""
module_name = "shopping_cart.py"
class_name = "ShoppingCart"


def run():
    """
    Run the research crew.
    """
    inputs = {
        'requirements': requirements,
        'module_name': module_name,
        'class_name': class_name
    }

    # Create and run the crew
    result = EngineeringTeam().crew().kickoff(inputs=inputs)


if __name__ == "__main__":
    run()