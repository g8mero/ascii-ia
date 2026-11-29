import PIL
import numpy as np

# opens and displays image
from PIL import Image
img = Image.open('./assets/rubiks-cube.jpeg')
"""img.show()"""

# prints image size
print(img.size) # note: img.size() is wrong, as size is an attribute rather than a method. Use img.size