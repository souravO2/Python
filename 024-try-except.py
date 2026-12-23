try:
    f = open("textfile.txt")
    var = bad_var
except FileNotFoundError:
    # this exception is if no file is found
    print("Sorry, no such file exists.")
except Exception as e:
    # this is for any error
    print(f"Sorry, something went wrong. ({e})")
else:
    print(f.read())
    f.close()
finally:
    # this runs no matter what
    print("trying try-except.")

# learn raising manual exception later