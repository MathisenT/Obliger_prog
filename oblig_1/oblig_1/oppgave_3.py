
#Tar først to inputs fra bruker. Ønsket å gjøre så bruker ikke hadde mulighet til å
#kortslutte programmet med ugyldige verdier. Prøvde da på dette.

#velkomstbeskjed til bruker
print("Let's do some math! Calculate using two whole numbers:")

# While True:, slik at løkken kjøres med en gang den nås, uten å trenge en definert variabel først.
# Dersom input er en int, brytes løkken. Bruker må gi ny input dersom den første er ugydlig.
# ValueError for å fjerne weak warnings, men except kunne stått alene i dette tilfellet.
while True:
    value_1 = input("First number: ")
    try:
        value_1 = int(value_1)
        break

    except ValueError:
        print(f"Oops, '{value_1}' is an invalid input.. Try a whole number instead!\n")


# Samme løkke som for value_1
# La til verdien for value_1 i printen som returneres ved feil input, for visuell klarhet for bruker.
while True:
    value_2 = input("second number: ")
    try:
        value_2 = int(value_2)
        break

    except ValueError:
        print(f"Oops, '{value_2}' is an invalid input.. Try a whole number instead!\n\nFirst number: {value_1}")


# Printer resultatet av utregningene med alle operatorene i konsollen.
# Brukte f-strings rett i variabelen for å spare tastetrykk her, og lenger ned i koden.
# Indent på regnestykkene for å gjøre output lettleselig.
print()
print("All operators:")
gange = f"\t{value_1} * {value_2} = {value_1 * value_2}"
print(gange)

dele = f"\t{value_1} / {value_2} = {value_1 / value_2}"
print(dele)

pluss = f"\t{value_1} + {value_2} = {value_1 + value_2}"
print(pluss)

minus = f"\t{value_1} - {value_2} = {value_1 - value_2}"
print(minus)

modulo = f"\t{value_1} % {value_2} = {value_1 % value_2}"
print(modulo)

opphoye = f"\t{value_1} ** {value_2} = {value_1 ** value_2}"
print(opphoye)

dele_ned = f"\t{value_1} // {value_2} = {value_1 // value_2}"
print(dele_ned)

print()
print()


# Kunne hatt denne på toppen, men ville ha oppgaven som beskrevet først.
# Ville også her prøve å gjøre det umulig for bruker å kortslutte programmet med ugyldige inputs.
# Spør om en spesifik operator. Mer som en kalkulator.
operator = input("Specific operator?: ")

# Definerer operatorene vi kan bruke i en variabel
all_operators = "*, /, +, -, %, **, //"

# Mens input fra operator ikke er i variablene med alle operatorene, spør den om ny input.
# strip() for å gjøre at en input som inneholdt en gyldig operator, men med whitespace "   *  " feks, blir
# gjort om til bare "*". Operator med whitespace ville produsert feilmelding når den kom til utregningen.
while (operator.strip()) not in all_operators:
    operator = input("\nInvalid operator...\nValid operators: '*, /, +, -, %, **, //' \nTry again: ")

# En strip() her også, med samme funksjon, dersom bruker hoppet over while loopen ved å gi gyldig input med en gang.
# Med "  * " ville den funnet inputen i all_operators, og prøvd å sette det inn i operasjonen.
# Regner så med variablene satt øverst i oppgaven, og printer hele regnestykket i konsollen.
# Indent i variablen for å gjøre output mer lettleselig.
operator = (operator.strip())
if operator == "*":
    print(gange)
elif operator == "/":
    print(dele)
elif operator == "+":
    print(pluss)
elif operator == "-":
    print(minus)
elif operator == "%":
    print(modulo)
elif operator == "**":
    print(opphoye)
elif operator == "//":
    print(dele_ned)
