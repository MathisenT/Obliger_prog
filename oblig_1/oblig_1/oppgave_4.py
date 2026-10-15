# Definerer variablene
a = 6
b = 3
c = 2

print("Lets solve some math problems:\n")

# lagrer svar verdien i en variabel, og outputter hele regnestykket til konsoll via en f-string.
# print() å skape litt rom.
# Alle svar som float for consistency i output.
calc_a = a + (b * c)
print(f"\t{a} + ({b} * {c}) = {float(calc_a)}")
print()

calc_b = (a + b) * c
print(f"\t({a} + {b}) * {c} = {float(calc_b)}")
print()

calc_c = a / b / c
print(f"\t{a} / {b} / {c} = {float(calc_c)}")
print()

calc_d = a / (b / c)
print(f"\t{a} / ({b} / {c}) = {float(calc_d)}")
