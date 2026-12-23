# prompt = "If you tell us who you are, we can personalize the message you see."
# prompt += "\nWhat is your first name? "
# name = input(prompt)
# print(f'\nHello, {name}!')

# age = int(input("How old are you? "))
# print(type(age))
# print(int(age))

# prompt = "\nTell me something, and I will repeat it back to you : "
# prompt += "\nEnter 'quit' to end the program. "
# active = True
# while True:
#   message = input(prompt)
#   if message == 'quit' :
#     break
#   else :
#     print(message)


# def print_models(unprinted_designs, completed_models):
#     while unprinted_designs:
#         current_design = unprinted_designs.pop()
#         print("Printing model : " + current_design)
#         completed_designs.append(current_design)


# def show_completed_models(completed_models):
#     print("the following models have been printed")
#     for completed_design in completed_designs:
#         print(completed_design)


# unprinted_designs = ["iphone case", "robot pendant", "dodecahedron"]
# completed_designs = []

# print_models(unprinted_designs,completed_designs)
# show_completed_models(completed_designs)


def make_pizza(size, *toppings):
    print(f"Making a {str(size)}-inch pizza with the following toppings: ")
    for topping in toppings:
        print(" - ", topping)


make_pizza(16, "papperoni")
make_pizza(12, "mushroom", "green peppers", "extra cheese")

