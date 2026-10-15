import random

# Oppretter funskjon med formatert utskrift
def random_number_format():
    print("---- ---- ---- ---- ----")
    print("---- ----      ---- ----")
    print(f"---- ----  {random.randrange(1, 100)}  ---- ----")
    print("---- ----      ---- ----")
    print("---- ---- ---- ---- ----")


# Kaller funskjonen ønsket antall ganger med for løkke
for numbers in range(5):
    random_number_format()