# list
li = [9, 1, 8, 2, 7, 3, 5, 6, 3, 8]

# sorted() func return a new list , while the .sort() method sorts the list and returns none
s_li = sorted(li)  # doesnt change the original

print(s_li)  # [1, 2, 3, 3, 5, 6, 7, 8, 8, 9]
print(li)  # [9, 1, 8, 2, 7, 3, 5, 6, 3, 8]
li.sort()  # changes the original
# print(li)  # [1, 2, 3, 3, 5, 6, 7, 8, 8, 9]

reversed_li = sorted(li, reverse=True)
print(reversed_li)  # [9, 8, 8, 7, 6, 5, 3, 3, 2, 1]

# tuple
# tuple doesnt have .sort() method

tup = (9, 1, 8, 2, 7, 3, 6, 4, 5)
s_tup = sorted(tup)  # returns a sorted list
print(s_tup)  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# dict
di = {"name": "s0v", "job": "programming", "age": None, "os": "linux"}
s_di = sorted(di)  # returns sorted keys
print(s_di)  # ['age', 'job', 'name', 'os']

# sorting with the abs value
li = [-6, -5, -4, 1, 2, 3]
s_li = sorted(li, key=abs)
print(s_li)  # [1, 2, 3, -4, -5, -6]


class Employee:
    def __init__(self, name, age, salary):
        self.name = name
        self.age = age
        self.salary = salary

    def __repr__(self):
        return f"{self.name},{self.age},${self.salary}"


e1 = Employee("Carl", 37, 70000)
e2 = Employee("Sarah", 29, 80000)
e3 = Employee("John", 43, 90000)

employees = [e1, e2, e3]


def e_name(emp):
    return emp.name


def e_salary(emp):
    return emp.salary


s_employees = sorted(employees, key=e_name)  # key takes a function
print(s_employees)
s_employees = sorted(employees, key=e_salary, reverse=True)
print(s_employees)

# sorting using lambda func
s_employees = sorted(employees, key=lambda e: e.name)
print(s_employees)

# using built in module
from operator import attrgetter

s_employees = sorted(employees, key=attrgetter("age"), reverse=True)
print(s_employees)
