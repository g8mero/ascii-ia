import PIL
import numpy as np

# opens and displays image
from PIL import Image
rubiks = Image.open('./assets/rubiks-cube.jpeg')

circle = Image.open('./assets/gradient-circle.png')


print(rubiks.size)

arr = np.array(rubiks) # converts image to array

print("arr: ")
print(arr)


"""print("lets get the rgb values for pixel coordinate (123, 123) from rubiks")
# the array has [height, width, rgb]
print(arr[123][123]) # prints [167  45  44]

#now, to get a 2d array for each pixel's red channel value
print(arr[:,:,0])

#avg red intensity:
print(arr[:,:,0].mean()) # gives 151 for rubiks, 148 for circle."""

# computing brightness

arr = arr.astype(float)

red = arr[:,:,0]
green = arr[:,:,1]
blue = arr[:,:,2]

luminance = 0.299*(red)+0.587*(green)+0.114*(blue)

print(luminance.shape) #(height, width), size of img. e.g (332, 249) for rubiks instead of (249,332))
print(luminance.min()) # 0 for cicle and rubiks because it has black
print(luminance.max()) #255 for circle because it has pure white 254.43 for rubiks as it doesn have pure white
