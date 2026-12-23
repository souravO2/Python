import random

value = random.random()  # gives value from 0 to 1
print(value)

x = random.uniform(1, 10)
print(x)

# for random integer
intx = random.randint(1, 6)
print(intx)

greetings = ["Hello", "Hi", "Hey", "Howdy", "Hola"]
randgreet = random.choice(greetings)
print(randgreet + ", s0v!")

colors = ["Red", "Black", "Green"]
results = random.choices(colors, weights=[18, 18, 2], k=10)
print(results)

deck = list(range(1, 53))
random.shuffle(deck)
print(deck)

# sample gives unique values from list
hand = random.sample(deck, k=5)
print(hand)


first_names = [
    "John",
    "Michael",
    "David",
    "James",
    "Robert",
    "Daniel",
    "William",
    "Thomas",
    "Joseph",
    "Matthew",
    "Emma",
    "Olivia",
    "Sophia",
    "Isabella",
    "Ava",
    "Mia",
    "Charlotte",
    "Amelia",
    "Emily",
    "Grace",
]

last_names = [
    "Smith",
    "Johnson",
    "Brown",
    "Taylor",
    "Anderson",
    "Thomas",
    "Jackson",
    "White",
    "Harris",
    "Martin",
    "Thompson",
    "Garcia",
    "Martinez",
    "Robinson",
    "Clark",
    "Lewis",
    "Walker",
    "Hall",
    "Allen",
    "Young",
]

street_names = [
    "Maple Street",
    "Oak Avenue",
    "Pine Road",
    "Cedar Lane",
    "Washington Street",
    "Lake View Drive",
    "Sunset Boulevard",
    "Hillcrest Road",
    "River Road",
    "Park Avenue",
    "Willow Street",
    "Highland Avenue",
    "Meadow Lane",
    "Cherry Street",
    "Lincoln Road",
    "Forest Drive",
    "Springfield Avenue",
    "Birch Road",
]

fake_cities = [
    "Springfield",
    "Riverton",
    "Fairview",
    "Greenville",
    "Brookfield",
    "Oakdale",
    "Franklin",
    "Georgetown",
    "Clinton",
    "Madison",
    "Ashford",
    "Millbrook",
    "Cedarville",
    "Westfield",
    "Lakewood",
    "Kingsport",
]

states = [
    "California",
    "Texas",
    "Florida",
    "New York",
    "Ohio",
    "Georgia",
    "Washington",
    "Arizona",
    "Colorado",
    "Nevada",
    "Oregon",
    "Michigan",
    "Virginia",
    "Illinois",
    "Pennsylvania",
    "Utah",
]

for num in range(5):
    first = random.choice(first_names)
    last = random.choice(last_names)

    phone = f"{random.randint(100,999)}-555-{random.randint(1000,9999)}"

    street_num = random.randint(100, 999)
    street = random.choice(street_names)
    city = random.choice(fake_cities)
    state = random.choice(states)
    zip_code = random.randint(10000, 99999)
    address = f"{street_num} {street}, {city} {state} {zip_code}"

    email = first.lower() + last.lower() + "@email.com"

    print(f"{first} {last}\n{phone}\n{address}\n{email}\n")
