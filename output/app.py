import gradio as gr
from shopping_cart import ShoppingCart, get_item_price, get_available_stock

shopping_cart = ShoppingCart(cart_id="cart1", tax_rate=8.25)

def create_cart():
    global shopping_cart
    shopping_cart = ShoppingCart(cart_id="cart1", tax_rate=8.25)
    return "New cart created."

def add_item(sku, quantity):
    if shopping_cart.add_item(sku, quantity):
        return f"Item {sku} added with quantity {quantity}."
    return "Failed to add item: insufficient stock."

def update_item(sku, quantity):
    if shopping_cart.update_item_quantity(sku, quantity):
        return f"Item {sku} updated to quantity {quantity}."
    return "Failed to update item: insufficient stock."

def remove_item(sku):
    if shopping_cart.remove_item(sku):
        return f"Item {sku} removed from cart."
    return "Failed to remove item."

def apply_discount(discount_type, value):
    value = float(value)
    shopping_cart.apply_discount({'type': discount_type, 'value': value})
    return f"Discount of {value} {discount_type} applied."

def view_cart():
    subtotal = shopping_cart.calculate_subtotal()
    discounts = shopping_cart.calculate_discounts()
    taxes = shopping_cart.calculate_taxes()
    items = shopping_cart.items
    return {
        "Items": items,
        "Subtotal": subtotal,
        "Discounts": discounts,
        "Taxes": taxes
    }

def checkout():
    return shopping_cart.proceed_to_checkout()

def order_history():
    return shopping_cart.view_order_history()

with gr.Blocks() as demo:
    gr.Markdown("# Shopping Cart Demo")
    
    with gr.Row():
        create_cart_btn = gr.Button("Create Cart")
        order_history_btn = gr.Button("Order History")
    
    create_cart_btn.click(create_cart, outputs=[gr.Textbox()])
    order_history_btn.click(order_history, outputs=[gr.Json()])
    
    gr.Markdown("## Cart Operations")
    with gr.Row():
        sku_input = gr.Textbox(label="SKU")
        quantity_input = gr.Number(label="Quantity", precision=0)
        add_item_btn = gr.Button("Add Item")
        update_item_btn = gr.Button("Update Item")
        remove_item_btn = gr.Button("Remove Item")
    
    add_item_btn.click(add_item, inputs=[sku_input, quantity_input], outputs=[gr.Textbox()])
    update_item_btn.click(update_item, inputs=[sku_input, quantity_input], outputs=[gr.Textbox()])
    remove_item_btn.click(remove_item, inputs=[sku_input], outputs=[gr.Textbox()])
    
    with gr.Row():
        discount_type_input = gr.Radio(["percentage", "fixed"], label="Discount Type")
        discount_value_input = gr.Number(label="Discount Value")
        apply_discount_btn = gr.Button("Apply Discount")
    
    apply_discount_btn.click(apply_discount, inputs=[discount_type_input, discount_value_input], outputs=[gr.Textbox()])
    
    view_cart_btn = gr.Button("View Cart")
    view_cart_btn.click(view_cart, outputs=[gr.Json()])
    
    checkout_btn = gr.Button("Checkout")
    checkout_btn.click(checkout, outputs=[gr.Textbox()])

demo.launch()