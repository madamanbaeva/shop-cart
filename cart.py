cart = [
    {"name": "Дәптер", "price": 250, "quantity": 4}
]

def add_item(name, price, quantity, discount=0):
    if quantity <= 0:
        print("Қате: саны 0-ден үлкен болуы керек:", name)
        return
    cart.append({"name": name, "price": price, "quantity": quantity, "discount": discount})

def item_total(item):
    return item["price"] * item["quantity"] * (100 - item.get("discount", 0)) / 100

add_item("Қалам", 100, 2, 10)
add_item("Өшіргіш", 50, 0)
add_item("Сызғыш", 80, -1)
print(cart)
print("Қалам жеңілдікпен:", item_total(cart[1]))

def cart_total():
    return sum(item_total(item) for item in cart)

print("Жалпы сома:", cart_total())