import imageio.v3 as iio
from PIL import Image
import numpy as np

while True:
    try:
        amount = int(input("How many images will you upload? "))
        if amount > 0:
            break
        print("Please enter at least 1 image.")
    except ValueError:
        print("Invalid input. Please enter a number.")

fileList = []

for i in range(amount):
    fileName = input(f"Enter filename for image {i+1} (with extension, e.g., plane.jpg): ")
    fileList.append(fileName)

gifName = input("Enter the name for your gif (without extension): ")
imageList = []
target_size = None

for file in fileList:
    try:
        img = Image.open(file)
        if target_size is None:
            target_size = img.size
        if img.size != target_size:
            img = img.resize(target_size)

        imageList.append(np.array(img))

    except Exception as e:
        print(f"Error: {file} could not be processed! {e}")

if imageList:
    iio.imwrite(f"{gifName}.gif", imageList, duration = 100, loop = 0)
    print(f"--'{gifName}.gif'-- generated successfully!")
else:
    print("No valid images found.")
