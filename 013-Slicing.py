my_list = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
#          0, 1, 2, 3, 4, 5, 6, 7, 8, 9 +ve index
#        -10,-9,-8,-7,-6,-5,-4,-3,-2,-1 -ve index

print(my_list[5])  # 5
print(my_list[-2])  # 8

# list[start: end: step]

print(my_list[0:6])  # 0 to 5
print(my_list[-7:6])  # 3 to 5

print(my_list[4:])  # 4 to 9
print(my_list[:5])  # 0 to 4

print(my_list[0:-1:2])  # [0,2,4,6,8]
print(my_list[-1:2:-1])  # [9, 8, 7, 6, 5, 4, 3]

# example
sample_url = "https://s0v.dev"

# reversing the url
print(sample_url[::-1])  # reverse of the string

# getting the top domain
print(sample_url[-4:])  # .dev
