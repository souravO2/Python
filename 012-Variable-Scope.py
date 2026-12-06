"""
LEGB
Local > Enclosing > Global > Built-in
"""

x = "global x"
greet = "hello"


def text():
    global greet  # telling to change the global greet as the local, also if no global variable exist it still works outside local scope for this
    greet = "not hello"
    x = "local x"
    y = "local y"  # local scope
    print(y)  # local y
    print(x)  # local x
    print(greet)  # not hello


text()
# print(y) # error, cant access a local scope variable outside its scope
print(x)  # global x
print(greet)  # not  hello


# enclosing (nested functions)
def outer():
    x = "outer x"

    def inner():
        # nonlocal x # changes the outer x
        x = "inner x"
        print(x)  # if inner x didn't exsited then it would print outer x

    inner()
    print(x)


outer()  # inner x, outer x
print(x)  # global x
