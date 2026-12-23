from collections import namedtuple

Color = namedtuple("Color", ["red", "green", "blue"])
color = Color(55, 155, 255)
white = Color(255, 255, 255)

print(color[0])  # 55

print(color.red)  # 55

print(white.red)  # 255
