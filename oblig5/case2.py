from datetime import date
car_register = {
    "toyotaBZ4X": {
        "brand": "Toyota",
        "model": "Corolla",
        "price": 96_000,
        "year": 2012,
        "month": 8,
        "new": False,
        "km": 163_000
    },
    "pugeot408": {
        "brand": "Pugeot",
        "model": "408",
        "price": 330_000,
        "year": 2019,
        "month": 1,
        "new": False,
        "km": 40_000
    },
    "audiRS3": {
        "brand": "Audi",
        "model": "RS3",
        "price": 473_000,
        "year": 2022,
        "month": 2,
        "new": True,
        "km": 0
    },
}

NEW_CAR_REGISTRATION_FEE = 8745
RENT_CAR_PERCENTAGE = 0.4
RENT_NEW_CAR__FEE = 1000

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
          f"Condition: {condition}"
          f"Km: {car["km"]}")


# oppg 2
def create_car(all_registered_cars,brand, model, price, year,
               month, new=False, km=0):

    car_model = (brand.lower()+model)
    car_info = {"brand": brand, "model": model, "price": price, "year": year,
                "month": month, "new": new, "km": km}

    duplicate_car_mark = 2
    if car_model in all_registered_cars:
        car_model = f"{car_model}-{duplicate_car_mark}"
        all_registered_cars[car_model].update(car_info)
        duplicate_car_mark += 1

    else:
        all_registered_cars.update({car_model:car_info})

    return {car_model: car_info}


# oppg 3
def get_car_age(all_registered_cars, car_key):
    current_date = date.today()
    return current_date.year - all_registered_cars[car_key]["year"]

# oppg 4
def rent_car_monthly(all_registered_cars, car_key):
    new_car_tax = 1000

    monthly_cost_to_rent = round((all_registered_cars[car_key]["price"] / 12), 2)

    if all_registered_cars[car_key]["new"]:
        monthly_cost_to_rent += new_car_tax

    return monthly_cost_to_rent

# oppg 5
def next_eu_control(all_registered_cars, car_key):
    manufacturing_year = int(all_registered_cars[car_key]["year"])
    manufacturing_month = all_registered_cars[car_key]["month"]

    eu_control_interval = 2
    next_check = manufacturing_year + eu_control_interval
    return f"{next_check}-{manufacturing_month}-1"

# oppg 6
def calculate_total_price(all_registered_cars, car_key):
    current_date = date.today()
    car_age = current_date.year - all_registered_cars[car_key]["year"]


    if all_registered_cars[car_key]["new"]:
        car_tax = 10783
    elif car_age <= 3:
        car_tax = 6681
    elif 4 <= car_age <= 11:
        car_tax = 4034
    elif 12 <= car_age <=29:
        car_tax = 1729
    elif car_age >= 30:
        car_tax = 0

    return all_registered_cars[car_key]["price"] + car_tax

print(calculate_total_price(car_register, "audiRS3"))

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
        if self.new:
            condition = "New"
        else:
            condition = "Used"
        print(f"Brand: {self.brand}\n"
              f"Model: {self.model}\n"
              f"Price: {self.price}\n"
              f"Manufactured: {self.year}-{self.month}\n"
              f"Condition: {condition}"
              f"Km: {self.km}")


    def get_car_age(self):
        current_date = date.today()
        return current_date.year - self.year

    def rent_car_monthly(self):
        new_car_tax = 1000
        monthly_cost_to_rent = round((self.price / 12), 2)

        if self.new:
            monthly_cost_to_rent += new_car_tax

        return monthly_cost_to_rent


    def next_eu_control(self):
        manufacturing_year = int(self.year)
        manufacturing_month = self.month

        eu_control_interval = 2
        next_check = manufacturing_year + eu_control_interval
        return f"{next_check}-{manufacturing_month}-1"


    def calculate_total_price(self):
        current_date = date.today()
        car_age = current_date.year - self.year

        if self.new:
            car_tax = 10783
        elif car_age <= 3:
            car_tax = 6681
        elif 4 <= car_age <= 11:
            car_tax = 4034
        elif 12 <= car_age <= 29:
            car_tax = 1729
        elif car_age >= 30:
            car_tax = 0

        return self.price + car_tax

