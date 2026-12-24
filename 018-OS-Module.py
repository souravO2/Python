from datetime import datetime
import os

print(
    os.getcwd()
)  # gets the current working directory / /home/sourav/Documents/Projects/Python

# to change working directory
os.chdir("/home/sourav/Documents/")
print(os.getcwd())  # /home/sourav/Documents/

print(os.listdir())  # gives the list of files/folder in the cwd

# to create a folder/file on cwd
os.mkdir("OS-Demo")  # creates a OS-Demo folder in the cwd
# to create deep folder inside folder on cwd
os.makedirs("OS-MakeDirs-Demo/Inside-MakeDirs")

# to delete a folder/file on cwd
os.rmdir("OS-Demo")

# to rename a folder/file on cwd
os.rename("OS-Demo", "OS-Demonstration")

# to see file information
print(os.stat("OS-Demonstration").st_size)  # in bytes
mod_time = os.stat("OS-Demonstraion").st_mtime  # last modification timestamp
# to make it human readable

print(datetime.fromtimestamp(mod_time))

# to print all the files/folders in a directory
for dirpath, dirnames, filenames in os.walk("/home/sourav/Documents/"):
  print("Current Path : ", dirpath)
  print("Directories : ", dirnames)
  print("Files : ", filenames)

# to access a environment variable
print(os.environ.get("HOME"))  # /home/sourav

# manipulating paths
file_path = os.path.join(os.environ.get("HOME"), "py-text.txt")
print(file_path)  # /home/sourav/py-text.txt

# gives the basename of the path
print(os.path.basename("/home/sourav/py-text.txt"))  # py-text.txt
print(os.path.dirname("/home/sourav/py-text.txt"))  # /home/sourav

# to check if a path exists
print(os.path.exists("/home/sourav/py-text.txt"))  # boolean value

# to check if something is a dir or a file
print(os.path.isdir("/home/sourav/"))  # boolean value
print(os.path.isfile("/home/sourav/"))  # boolean value

# to split path and extension
# ('/home/sourav/py-text', '.txt')
print(os.path.splitext("/home/sourav/py-text.txt"))
