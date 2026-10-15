# velkomstmelding med presentasjon av oppgaven.
print("\nHva er svaret på det ultimate spørsmålet om livet, universet og alle ting?\nHint: Det er et tall.")

# løkke som kjører helt til bruker avgir rett svar.
# En ekstra for å påse at bruker avgir et tall.
while True:
    bruker_input = input("\nSvar: ")
    while True:
        if bruker_input.isdigit():
            bruker_input = int(bruker_input)
            break
        bruker_input = input(f"{bruker_input} ikke gyldig..\nHint: Det er et tall...\nSvar: ")
    if bruker_input == 42:
        print("Det stemmer, meningen med livet er 42!")
        break
    elif 30 <= bruker_input <=50:
        print("Nærme, men feil!\nPrøv igjen!")
    else:
        print("FEIL!")
