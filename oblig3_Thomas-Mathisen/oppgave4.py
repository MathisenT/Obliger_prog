import random

# Oppretter funksjon med utregning
def calculate_volume(lenght, width, height):
    calc = lenght * width * height
    calc_format = f"{lenght} * {width} * {height} = {calc}"
    return calc_format

# Kaller funkjsonen og generere verdier for utregning med randrange().
for iterations in range(5):
    print(calculate_volume((random.randrange(1,9)), (random.randrange(1, 9)), (random.randrange(1, 9))))
