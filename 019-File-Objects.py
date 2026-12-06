# reading
f = open("./Test-Subjects/file-object.txt", "r")
print(f.name)  # ./Test-Subjects/file-object.txt
print(f.read())  # prints whats inside the file

# we need to close the file
f.close()

# with automatically closes the file
with open("./Test-Subjects/file-object.txt", "r") as f:
  f_contents = f.readline()  # reads one lines at everycall
  f_allline = f.readlines()  # reads all line
  print(f_contents)
  print(f.read(100))  # reads first 100 char
  print(f.read(100))  # prints second 100 char

with open("./Test-Subjects/file-object.txt", "r") as f:
  for line in f:
    print(line, end="")  # prints one line at a time

with open("./Test-Subjects/file-object.txt", "r") as f:
  size_to_read = 10
  f_contents = f.read(size_to_read)
  while len(f_contents) > 0:
    print(f_contents, end="*")
    f_contents = f.read(size_to_read)
# 1. This is* a text fi*le for fil*e objects
# *2. with mu*ltiple lin*es of data*
# 3. third *line
# 4. fo*urth line
# *5. fifth l*ine.
# *

with open("./Test-Subjects/file-object.txt", "r") as f:
  size_to_read = 10
  f_contents = f.read(size_to_read)
  print(f_contents, end="")
  f.seek(0)  # 1. This is1. This is
  f_contents = f.read(size_to_read)
  print(f_contents)

# writing
# Note: the "w" method will overwrite the entire file.

with open("./Test-Subjects/test.txt", "w") as f:
  f.write("Test")
  f.write("text2")

with open("./Test-Subjects/file-object.txt", "r") as rf:
  with open("./Test-Subjects/test.txt", "w") as wf:
    for line in rf:
      wf.write(line)

# copying images
# to copy image we need to r and w in binary mode
with open("./Test-Subjects/sum-sign.svg", "rb") as rf:
  with open("./Test-Subjects/copy-of-sum.svg", "wb") as wf:
    chunk_size = 1003  # random size
    rf_chunk = rf.read(chunk_size)
    while len(rf_chunk) > 0:
      wf.write(rf_chunk)
      rf_chunk = rf.read(chunk_size)

# CRUD for file handling
# "r" to read file
# "a" to append
# "w" to write in the file
# "x" to create file
