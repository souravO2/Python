person = {"name": "Sourav", "age": 22}

sentence = (
    "My name is " + person["name"] + " and I am " + str(person["age"]) + " years old."
)

# best way / introduced in py3.6
sentence2 = f"My name is {person['name']} and I am {person['age']:.2f} years old"
print(sentence2)


class Person:
    def __init__(self, name, age, series):
        self.name = name
        self.age = age
        self.series = series


p1 = Person("Jack Reacher", 33, "reacher")

sentence3 = f"This is {p1.name}, {p1.age} years old, from {p1.series.title()} series."

for i in range(1,11):
  sentence = f"The value is {i}"
  print(sentence)

