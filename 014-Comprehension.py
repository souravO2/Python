# List Comprehensions
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# normally
my_list = []
for n in nums:
    my_list.append(n)
print(my_list)

# list comprehension
my_list_comp = [n for n in nums]
print(my_list_comp)  # copies

square = [n * n for n in nums]
print(square)  # squared

# i want 'n' for each 'n' in nums if 'n' is even
evens = []
for n in nums:
    if n % 2 == 0:
        evens.append(n)
print(evens)  # [2, 4, 6, 8, 10]

evens_comp = [n for n in nums if n % 2 == 0]

# i want a (letter, num) pair for each letter in 'abcd' and each number in '0123'
my_list = []
for letter in "abcd":
    for num in range(4):
        my_list.append((letter, num))
print(my_list)  # [('a',0),('a',1),('a',2),('a',3)...]

my_list_comp = [(letter, num) for letter in "abcd" for num in range(4)]

# Dictionary Comprehensions
names = ["Bruce", "Clark", "Peter", "Logan", "Wade"]
heros = ["Batman", "Superman", "Spiderman", "Wolverine", "Deadpool"]

print(
    zip(names, heros)
)  # gives the memory address of that <zip object at 0x764942827040>
print(
    list(zip(names, heros))
)  # [('Bruce','Batman'),('Clark,'Superman')...] / list of tuples

# i want a dict{'name' : 'hero'} for each name, hero in zip(names,heros)
my_dict = {}
for name, hero in zip(names, heros):
    my_dict[name] = hero
print(my_dict)  # {'Bruce' : 'Batman', 'Clark' : 'Superman',...}

my_dict_comp = {name: hero for name, hero in zip(names, heros)}

# Set Comprehensions
nums = [1, 1, 2, 1, 3, 4, 3, 4, 5, 5, 6, 7, 8, 7, 9, 9]
my_set = set()
for n in nums:
    my_set.add(n)
print(my_set)  # {1, 2, 3, 4, 5, 6, 7, 8, 9}

my_set_comp = {n for n in nums}
print(my_set_comp)  # {1, 2, 3, 4, 5, 6, 7, 8, 9}

# Generator Expressions
# i want to yield 'n*n' for each 'n' in nums
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


def gen_func(nums):
    for n in nums:
        yield n * n


my_gen = gen_func(nums)
print(my_gen)  # <generator object gen_func at 0x764942913ac0>
print(list(my_gen))  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

my_gen_comp = (n * n for n in nums)  # this () doesnt mean tuple
print(list(my_gen_comp))
