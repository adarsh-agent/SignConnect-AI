
# ==================================================
# SIGNCONNECT AI
# DAY 5: NUMPY IMAGE PROCESSING
# ==================================================

import numpy as np

print("\n===== DAY 5: IMAGE NUMPY =====")


# 1. Create Black RGB Image

image = np.zeros(
    (5, 5, 3),
    dtype=np.uint8
)

print("Image shape:", image.shape)


# 2. Change Pixel Colours

image[0, 0] = [255, 0, 0]

image[1, 1] = [0, 255, 0]

image[2, 2] = [0, 0, 255]

print("Modified image:")
print(image)


# 3. Create Colour Regions

image[0, :] = [255, 0, 0]

image[1, :] = [0, 255, 0]

image[2, :] = [0, 0, 255]

print("Colour regions created!")


# 4. Image Cropping

cropped = image[0:3, 0:3]

print("Cropped shape:", cropped.shape)


# 5. RGB Channel Separation

red = image[:, :, 0]

green = image[:, :, 1]

blue = image[:, :, 2]

print("Red shape:", red.shape)
print("Green shape:", green.shape)
print("Blue shape:", blue.shape)


# 6. Grayscale Image

gray_image = np.random.randint(
    0, 256,
    size=(10, 10),
    dtype=np.uint8
)

print("Grayscale shape:", gray_image.shape)


# 7. Random RGB Image

random_image = np.random.randint(
    0, 256,
    size=(10, 10, 3),
    dtype=np.uint8
)

print("Random RGB shape:", random_image.shape)


# 8. Pixel Access

print("First pixel:", image[0, 0])

print("\nImage NumPy processing completed!")
