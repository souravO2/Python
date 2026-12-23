# using parentheses '()' after a function name means you are calling the function, which executes it.
# Without parentheses, you are simply referring to the function itself, meaning it is not executed yet and can be called later.


def decorator_function(original_function):
    def wrapper_function():
        return original_function()

    return wrapper_function


def display():
    print("'display' function ran.")


decorated_display = decorator_function(display)
decorated_display()  # 'display' function ran.


# explore this concept in-depth later
