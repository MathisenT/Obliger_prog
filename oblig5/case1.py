# Med såpass predefinerte rammer fra oppgave, føler jeg koden snakker for seg selv, så jeg valgte
# å ikke skrive kommentarer.

# ---------------
# Oppg 1
def print_ware_information(ware):
    print(f"Name: {ware["name"]}"
          f"\nPrice: {ware["price"]}"
          f"\nNumber in stock: {ware["number_in_stock"]}"
          f"\nDescription: {ware["description"]}")


# ---------------
# Oppg 2
def calculate_average_ware_rating(ware):
    try:
        return round(sum(ware["ratings"]) / len(ware["ratings"]), 1)
    except ZeroDivisionError:
        return "No ratings registered on item"



# ---------------
# Oppg 3
def get_all_wares_in_stock(all_wares):
    all_wares_in_stock = {}

    for key, ware in all_wares.items():
        if ware["number_in_stock"] > 0:
            all_wares_in_stock.update({key: ware})

    return all_wares_in_stock




# ---------------
# Oppg 4
def is_number_of_ware_in_stock(ware, number_of_ware):
    if ware["number_in_stock"] >= number_of_ware:
        return True
    else:
        return False



# ---------------
# Oppg 5
def get_total_stock_item(ware):
    return ware["number_in_stock"]


def add_number_of_ware_to_shopping_cart(ware_key, ware, shopping_cart, number_of_ware=1):

    in_stock = is_number_of_ware_in_stock(ware, number_of_ware)
    available_stock = ware["number_in_stock"] - shopping_cart.get(ware_key, 0)

    if available_stock <= 0:
        print(f"{ware["name"]} is not in stock, and could not be added to cart")

    elif in_stock == True and number_of_ware <= available_stock:
        if ware_key not in shopping_cart:
            shopping_cart.update({ware_key: number_of_ware})
            print(f"{number_of_ware} instance(s) of {ware_key} were added to cart!")

        else:
            updated_key_value = (shopping_cart.get(ware_key, 0) + number_of_ware)
            shopping_cart.update({ware_key: updated_key_value})
            print(f"Number of {ware_key} in cart updated to {updated_key_value}")

    else:
        shopping_cart.update({ware_key: shopping_cart.get(ware_key, 0) + available_stock})
        print(f"Only {available_stock} instance(s) of {ware["name"]} were available. These were added to the shopping cart")


# ---------------
# Oppgave 6
def calculate_shopping_cart_price(shopping_cart, all_wares, tax=0.25):
    total_value_cart = 0
    for key,value in shopping_cart.items():
        number_of_item_in_cart = int(value)
        for number in range(number_of_item_in_cart):
            total_value_cart += all_wares[key]["price"] (1 * tax)

    return total_value_cart
