cart = [
    {"name": "Дәптер", "price": 250, "quantity": 4}
]

def add_item(name, price, quantity):
    if quantity <= 0:
        print("Қате: саны 0-ден үлкен болуы керек:", name)
        return
    cart.append({"name": name, "price": price, "quantity": quantity})

add_item("Қалам", 100, 2)
add_item("Өшіргіш", 50, 0)
add_item("Сызғыш", 80, -1)
print(cart)