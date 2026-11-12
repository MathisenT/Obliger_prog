

test = {

    "name": "AMD Ryzen 9 5900X Processor",

    "price": 5590.0,

    "number_in_stock": 50,

    "ratings": [4.5, 4.0, 5.0, 5.0, 4.5, 3.0],

    "description": "All the cores and threads you'll need!"

}

test2 = {
    "ratings": []
}


inventory = {
    "amd_processor": {
        "name": "AMD Ryzen 9 5900X Processor",
        "price": 5590.0,
        "number_in_stock": 50,
        "ratings": [4.5, 4.0, 5.0, 5.0, 4.5, 3.0],
        "description": "All the cores and threads you'll need!",
    },
    "playstation_5": {
        "name": "PlayStation 5",
        "price": 5999.0,
        "number_in_stock": 0,
        "ratings": [5.0, 5.0, 4.5, 2.0, 5.0, 4.5, 4.0],
        "description": "Next generation console, never in stock!",
    },
    "hdmi_cable": {
        "name": "Belkin Ultra High Speed HDMI Cable - 2m",
        "price": 349.0,
        "number_in_stock": 3,
        "ratings": [5.0, 5.0, 4.5, 5.0, 5.0, 5.0],
        "description": "A high speed overprices HDMI cable!",
    }
}

# Oppgave 1
def print_ware_information(ware):
    print(f"Name: {ware["name"]}"
          f"\nPrice: {ware["price"]}"
          f"\nNumber in stock: {ware["number_in_stock"]}"
          f"\nDescription: {ware["description"]}")


print_ware_information(test)
print()

# Oppgave 2
def calculate_average_ware_rating1(ware):
    try:
        return round(sum(ware["ratings"]) / len(ware["ratings"]), 1)
    except ZeroDivisionError:
        return "No ratings registered on item"
print(calculate_average_ware_rating1(test2))
print()

# Oppgave 3
def get_all_wares_in_stock(all_wares):
    for items in all_wares:
        if int(all_wares[items]["number_in_stock"]) > 0:
            print_ware_information(all_wares[items])
            print()

get_all_wares_in_stock(inventory)

# Oppgave 4
def is_number_of_ware_in_stock(ware, number_of_ware):
    if ware["number_in_stock"] >= number_of_ware:
        return True
    else:
        return False


# Oppgave 5
cart = {}
def get_total_stock_item(ware):
    return ware["number_in_stock"]


def add_number_of_ware_to_shopping_cart(ware_key, ware, shopping_cart, number_of_ware=1):
    in_stock = is_number_of_ware_in_stock(ware, number_of_ware)

    if in_stock == True:
        if ware_key not in shopping_cart:
            #shopping_cart[ware_key] = number_of_ware
            shopping_cart.update({ware_key:number_of_ware})
            print(f"{number_of_ware} {ware_key} added to cart!")
        else:
            updated_key_value = (shopping_cart.get(ware_key,0) + number_of_ware)
            #shopping_cart[ware_key] = updated_key_value
            shopping_cart.update({ware_key:updated_key_value})
            print(f"Number of {ware_key} in cart updated to {updated_key_value}")



add_number_of_ware_to_shopping_cart("amd_processor",
inventory["amd_processor"], cart)
add_number_of_ware_to_shopping_cart("amd_processor",
inventory["amd_processor"], cart)
add_number_of_ware_to_shopping_cart("playstation_5",
inventory["playstation_5"], cart, 2)
add_number_of_ware_to_shopping_cart("hdmi_cable",
inventory["hdmi_cable"], cart, 3)
print(cart)

# Oppgave 6
def calculate_shopping_cart_price(shopping_cart, all_wares, tax=1.25):
    total_value_cart = 0
    for key,value in shopping_cart.items():
        number_of_item_in_cart = int(value)
        for number in range(number_of_item_in_cart):
            total_value_cart += all_wares[key]["price"] * tax

    return total_value_cart

print(calculate_shopping_cart_price(cart, inventory))