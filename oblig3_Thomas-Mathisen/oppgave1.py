# Oppretter dictionary
student = {
    "first name": "Ola",
    "last name": "Nordmann",
    "favourite course": "Programmering 1"
}
print("----- ----- ----- -----")
print(f"Student name: {student["first name"]} {student["last name"]}")

# Oppdaterer dicionary
student.update({"favourite course": "ITF10219 Programmering 1"})
student.update({"age": 42})

# Print til konsoll med formatering
print("----- ----- ----- -----")
print(f"---- Student Info ----\nStudent name: {student["first name"]} {student["last name"]}\nStudent age: {student["age"]}")
print(f"{student["first name"]}'s favorite course is {student["favourite course"]}")