import PIL
import numpy as np

# opens and displays image
from PIL import Image
rubiks = Image.open('./assets/rubiks-cube.jpeg')

circle = Image.open('./assets/gradient-circle.png')


print(rubiks.size)

arr = np.array(circle) # converts image to array

print("arr: ")
print(arr)


print("lets get the rgb values for pixel coordinate (123, 123) from rubiks")
# the array has [height, width, rgb]
print(arr[123][123]) # prints [167  45  44]

#now, to get a 2d array for each pixel's red channel value
print(arr[:,:,0])

#avg red intensity:
print(arr[:,:,0].mean()) # gives 151 for rubiks, 148 for circle.