# Generators in Python provide memory-efficiency benefits because they don't store all values in memory at once. Instead, they generate values one at a time, only when needed.


# normal way
def square_numbers(nums):
    result = []
    for i in nums:
        result.append(i * i)
    return result


my_nums = square_numbers([1, 2, 3, 4, 5])
print(my_nums)  # [1, 4, 9, 16, 25]


# generator
def square_numbers_by_gen(nums):
    for i in nums:
        yield (i * i)


nums = square_numbers_by_gen([1, 2, 3, 4, 5])
print(next(nums))  # 1
print(next(nums))  # 4
print(next(nums))  # 9
print(next(nums))  # 16
print(next(nums))  # 25
print(next(nums))  # error

for num in nums:
    print(num)

# list comprehension
my_numbers = [x * x for x in [1, 2, 3, 4, 5]]
print(my_numbers)  # [1, 4, 9, 16, 25]

# generator comprehension (just use '()' instead of '[]')
my_numbers = (x * x for x in [1, 2, 3, 4, 5])
print(my_numbers)  # <generator object <genexpr> at 0x786fc55edcb0>
# if u use list u also lose the performance
print(list(my_numbers))  # [1, 4, 9, 16, 25]
