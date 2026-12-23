cart = [
    {"name": "Дәптер", "price": 250, "quantity": 4}
]

def add_item(name, price, quantity, discount=0):
    cart.append({"name": name, "price": price, "quantity": quantity, "discount": discount})

def item_total(item):
    return item["price"] * item["quantity"] * (100 - item.get("discount", 0)) / 100

add_item("Қалам", 100, 2, 10)
print(cart)
print("Қалам жеңілдікпен:", item_total(cart[1]))