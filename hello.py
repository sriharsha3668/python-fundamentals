# This is a sample Python script that demonstrates basic functionality.

# This is another comment

"""

This is a multi-line comment

"""
import requests

response = requests.get('https://api.github.com')
print(response.status_code)

print("Hello, World!")

first_name = "Alice"

age = 25

last_name = "Johnson"
full_name = f"{first_name} {last_name}"



my_long_string = """This is a long string that spans multiple lines."""


long_dash= "-" * 30
print(long_dash)

len(long_dash)
string = "My name is Sri Harsha"
len(string)


is_logged_in = True

age = 17

can_vote = age == 18 
print(can_vote)


age = 25

has_license = True

drunk = False

can_drive = age >= 18 and has_license and not drunk
print(can_drive)


name = "Dave"

string = f"My name is {name}!"

print(string)

print(string.title())


temperature = 25

if temperature > 25:
    print("It is a hot day!")
elif temperature == 25:
    print("It is a warm day!")
else:
    print("It is not a hot day!")


has_ticket = True
age = 20

if has_ticket:
    if age >= 18:
        print("You can enter the concert.")
    else:
        print("You are too young to enter the concert.")
else:
    print("You need a ticket to enter the concert.")


for i in range(5):
    print(i)



for i in range (1, 12, 2):
    print(i)


age = 25
has_license = False
my_list = ["Alice", 25, True, False]

print(my_list)  # Output: 25

has_license = my_list[-1]
print(has_license)  # Output: False

my_list[0] = "Harsha"

my_list.append("Alice")
my_list.remove("Alice")

my_list.insert(1, "Alice")

print(len(my_list))  # Output: 4


person = {
    "name": "Alice",
    "age": 25,
    "city": "New York"
}

print(person["city"])

person["has_license"] = True

del person["has_license"]


print(person) 

print(person.values()) # Output: dict_values(['Alice', 25, 'New York'])

print(person.keys())

# Tuple is a immutable data structure in Python. Once a tuple is created, its elements cannot be modified, added, or removed. Tuples are defined using parentheses ().

empty_set = set()

numbers = (1, 2, 3, 4, 5)

colors = ("red", "green", "blue")

# numbers[1] = "green"  # This would cause an error since tuples are immutable


numbers = {1, 2, 3, 4, 5}
fruits = set(["apple", "banana", "cherry"])

if "kiwi" in fruits:
    print("Kiwi is in the set fruits.")
else:
    print("It is not in the set fruits.")


