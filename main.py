from convert import image_to_ascii

imagePath = input("Enter the path to the image: ")
blockWidth = int(input("Enter the block width: "))
aspectRatio = float(input("Enter the aspect ratio: "))
ramp = " .:-=+*#%@"

ascii_art = image_to_ascii(imagePath, blockWidth, aspectRatio, ramp)

for i in range(len(ascii_art)):
    print(ascii_art[i])