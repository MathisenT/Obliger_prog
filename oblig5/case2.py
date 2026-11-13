from datetime import date

# Med såpass predefinerte rammer fra oppgave, føler jeg koden snakker for seg selv, så jeg valgte
# å ikke skrive kommentarer.

# ---------------
# oppg 1
def print_car_information(car):
    if car["new"]:
        condition = "New"
    else:
        condition = "Used"
    print(f"Brand: {car["brand"]}\n"
          f"Model: {car["model"]}\n"
          f"Price: {car["price"]}\n"
          f"Manufactured: {car["year"]}-{car["month"]}\n"
          f"Condition: {condition}\n"
          f"Km: {car["km"]}")


# ---------------
# oppg 2
def create_car(all_registered_cars,brand, model, price, year,
               month, new=False, km=0):

    car_model = (brand.lower()+model)
    car_info = {"brand": brand, "model": model, "price": price, "year": year,
                "month": month, "new": new, "km": km}

# ville ha en måte å håndtere duplikater av samme modell på,
# uten at nøkkel verdien bare ble overskrevet.
# Dette introduserte imidlertid en rekke andre problemer med resten av oppgavekoden, så kommenterer det ut.

    # if car_model in all_registered_cars:

        # if isinstance(all_registered_cars[car_model], list):
        #     all_registered_cars[car_model].append(car_info)
        # else:
            # temp_list = []
            # temp_list.append(all_registered_cars[car_model])
            # temp_list.append(car_info)
            # all_registered_cars[car_model] = temp_list

    # else:
    all_registered_cars.update({car_model:car_info})

    return car_info


# ---------------
# oppg 3
def get_car_age(car):
    current_date = date.today()
    return current_date.year - car["year"]

# ---------------
# oppg 4
def rent_car_monthly_price(car):
    new_car_tax = 1000

    monthly_cost_to_rent = round((car["price"] * 0.4 / 12), 2)

    if car["new"]:
        monthly_cost_to_rent += new_car_tax

    return monthly_cost_to_rent

# ---------------
# oppg 5
def next_eu_control(car):
    manufacturing_year = int(car["year"])
    manufacturing_month = car["month"]

    eu_control_interval = 2
    next_check = date(manufacturing_year + eu_control_interval, manufacturing_month, 1)

    while next_check < date.today():
        next_check = date(next_check.year + eu_control_interval, manufacturing_month, 1)

    return next_check

# ---------------
# oppg 6
def calculate_total_price(car):
    car_age = get_car_age(car)

    car_fees = {
        "new": 10783,
        "0-3": 6681,
        "4-11": 4034,
        "12-29": 1729,
        "30+": 0
    }

    if car["new"]:
        car_tax = car_fees["new"]
    elif car_age <= 3:
        car_tax = car_fees["0-3"]
    elif 4 <= car_age <= 11:
        car_tax = car_fees["4-11"]
    elif 12 <= car_age <=29:
        car_tax = car_fees["12-29"]
    elif car_age >= 30:
        car_tax = car_fees["30+"]

    return car["price"] + car_tax


# ---------------
# oppg 7
class Car:
    def __init__(self, brand, model, price, year, month, new=False, km = 0):
        self.brand = brand
        self.model = model
        self.price = price
        self.year = year
        self.month = month
        self.new = new
        self.km = km


    def print_car_information(self):
        pass

    def get_car_age(self):
        pass

    def rent_car_monthly_price(self):
        pass

    def next_eu_control(self):
        pass

    def calculate_total_price(self):
        pass

# Jeg har inkludert metodene som henter ut og behandler informasjon om en enkelt bil, som i klassen vil bli et
# objekt av klassen Car. Disse metodene passer naturlig i klassen, da de i stedet for å trenge tilgang til
# dictionaries, får nødvendig data rett fra klassens attributter.

