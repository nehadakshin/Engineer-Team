```markdown
# shopping_cart.py

## Overview

This Python module provides the implementation for a shopping cart system in an e‑commerce platform, allowing for the creation and management of shopping carts, application of discounts, tax calculations, inventory validation, and checkout process management including order history viewing.

## Class Definitions and Method Signatures

### ShoppingCart

- **Attributes**:
  - `cart_id: str` – Unique identifier for the cart.
  - `items: dict` – A dictionary containing item SKUs and their respective quantities.
  - `discounts: list` – A list of discounts to be applied.
  - `tax_rate: float` – Current tax rate configured for calculating taxes.
  - `orders: list` – List to capture all past checked-out orders.

- **Methods**:
  - `__init__(cart_id: str, tax_rate: float)`
    - Initializes a new shopping cart with a unique ID and a given tax rate.

  - `add_item(sku: str, quantity: int) -> bool`
    - Adds a specified quantity of an item to the cart. Validates inventory availability before addition.

  - `update_item_quantity(sku: str, quantity: int) -> bool`
    - Updates the quantity of an existing item in the cart. Validates inventory availability before updating.

  - `remove_item(sku: str) -> bool`
    - Removes an item completely from the cart.

  - `apply_discount(discount: dict) -> None`
    - Applies a discount to the current shopping session. Discounts could be either percentage or fixed.

  - `calculate_subtotal() -> float`
    - Calculates the subtotal of items in the cart, before any discounts or taxes.

  - `calculate_discounts() -> float`
    - Calculates the total discount amount to be applied.

  - `calculate_taxes() -> float`
    - Computes the tax based on the taxable subtotal after discounts.

  - `validate_inventory() -> bool`
    - Ensures that all items in the cart have sufficient inventory for potential checkout.

  - `proceed_to_checkout() -> str`
    - If inventory is validated, creates an order capturing the snapshot of items, prices, discounts, taxes, and final total. Returns order status.

  - `view_order_history() -> list`
    - Returns a list of past orders with their statuses and timestamps.

### Order

- **Attributes**:
  - `order_id: str` – Unique identifier for the order.
  - `timestamp: datetime` – Timestamp of when the order was created.
  - `items_snapshot: dict` – A snapshot of items with quantities at the time of order creation.
  - `total_discounts: float` – The total discount applied.
  - `total_taxes: float` – The total tax applied.
  - `total_price: float` – The final total price after discounts and taxes.
  - `status: str` – Current status of the order (e.g., PENDING, PAID, CANCELLED).

- **Methods**:
  - `__init__(order_id: str, items_snapshot: dict, total_discounts: float, total_taxes: float, total_price: float)`
    - Initializes a new order with details captured from the cart during checkout.

  - `update_status(new_status: str) -> None`
    - Updates the status of an existing order.

## Helper Functions

- `get_item_price(sku: str) -> float`
  - An external function that returns the current price of an item by SKU.

- `get_available_stock(sku: str) -> int`
  - An external function that returns the number of units currently in stock for the given SKU.
```

This structure provides a clear delineation of classes and methods needed to implement the shopping cart and checkout functionality described in the requirements. It ensures each function has a single responsibility, adheres to the required business rules, and supports seamless integration with inventory and pricing systems.