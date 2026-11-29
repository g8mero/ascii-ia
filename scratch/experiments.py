import PIL
import numpy as np

# opens and displays image
from PIL import Image
rubiks = Image.open('./assets/rubiks-cube.jpeg')
"""rubiks.show()"""
circle = Image.open('./assets/gradient-circle.png')

"""# prints image size
print(rubiks.size) # note: img.size() is wrong, as size is an attribute rather than a method. Use img.size
 
# prints number and names of the bands in the image (i.e RGBA)
print(circle.mode)

# converting circle to rgb:
rgbCircle = circle.convert("RGB")
rgbCircle.save('./assets/rgbCircle.jpeg', "JPEG") 
print(rgbCircle.mode)"""

print(rubiks.size)

arr = np.array(rubiks) # converts image to array
print(arr)
print("Shape: ") 
print(arr.shape) # (height, width, # color channels) note: size flips from (x,y) in PIL to (y,x) in NumPy
# this gives (332, 249, 3), where 332 = height, 249 = width, 3 = # color channels: R, G, B.
print("Data type: ")
print(arr.dtype)
# uint 8: this stands for unsigned integer (non-negative whole numbers) of 8 bits (a byte), matching how RGB values (0 to 255) to be stored
