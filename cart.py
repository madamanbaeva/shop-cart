cart = [
    {"name": "Дәптер", "price": 250, "quantity": 4}
]

def add_item(name, price, quantity):
    cart.append({"name": name, "price": price, "quantity": quantity})

add_item("Қалам", 100, 2)
print(cart)