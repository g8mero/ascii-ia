import PIL
import numpy as np

# opens and displays image
from PIL import Image
rubiks = Image.open('./assets/rubiks-cube.jpeg')
rubiks.show()
circle = Image.open('./assets/gradient-circle.png')

# prints image size
print(rubiks.size) # note: img.size() is wrong, as size is an attribute rather than a method. Use img.size
 
# prints number and names of the bands in the image (i.e RGBA)
print(circle.mode)

# converting circle to rgb:
rgbCircle = circle.convert("RGB")
rgbCircle.save('./assets/rgbCircle.jpeg', "JPEG") 
print(rgbCircle.mode)