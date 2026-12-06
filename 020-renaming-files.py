# automate parsing and renaming of multiple files
import os

os.chdir("./Test-Subjects/renaming")

print(os.getcwd())  # crosscheck of the folder path

# Saturn-The Ringed Planet-#5.txt
# Mars-The Red Planet-#3.txt
# Jupiter-The Largest Planet-#4.txt
# Neptune-The Blue Planet-#10.txt
# Moon-Earth's Natural Satellite-#2.txt
# Earth-Our Solar System-#1.txt

for f in os.listdir():
  file_name, file_ext = os.path.splitext(f)
  f_title, f_course, f_num = file_name.split("-")
  f_title = f_title.strip()
  f_course = f_course.strip()
  f_num = f_num.strip()[1:].zfill(2)
  new_name = f"{f_num}-{f_title}-{f_course}{file_ext}"
  os.rename(f, new_name)

# 01-Earth-Our Solar System.txt
# 02-Moon-Earth's Natural Satellite.txt
# 03-Mars-The Red Planet.txt
# 04-Jupiter-The Largest Planet.txt
# 05-Saturn-The Ringed Planet.txt
# 10-Neptune-The Blue Planet.txt
