from PIL import Image
import os
ASCII_CHARS = "@%#*+=-:. "
def image_to_ascii(image_path, width=70):
    image = Image.open(image_path)
    aspect_ratio = image.height / image.width
    height = int(width * aspect_ratio * 0.55)
    image = image.resize((width, height))
    image = image.convert("L")
    pixels = image.getdata()
    ascii_string = ""
    for pixel in pixels:
        ascii_string += ASCII_CHARS[pixel * len(ASCII_CHARS) // 256]
    ascii_lines = []
    for i in range(0, len(ascii_string), width):
        ascii_lines.append(ascii_string[i:i+width])
    return ascii_lines