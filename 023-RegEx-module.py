import re

txt = "this is Saifur Rahman Sourav"
x = re.search("Saifur", txt)
print(x)  # <re.Match object; span=(8, 14), match='Saifur'>

# gives the first whitespace
# the 'r' means raw string
firstwp = re.search(r"\s", txt)
print(firstwp)  # <re.Match object; span=(4, 5), match=' '>

print(re.split(r"\s", txt, 2))  # ['this', 'is', 'Saifur Rahman Sourav']

# replace the whitespace with '5'
r5 = re.sub(r"\s", "5", txt, 2)
print(r5)  # this5is5Saifur Rahman Sourav

all = re.findall("s", txt)
print(all)  # ['s', 's']
