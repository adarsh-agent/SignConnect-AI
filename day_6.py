
# ==================================================
# SIGNCONNECT AI
# DAY 6: MATPLOTLIB VISUALIZATION
# ==================================================

import numpy as np
import matplotlib.pyplot as plt

from pathlib import Path

print("\n===== DAY 6: MATPLOTLIB =====")


# Create output folder

output_folder = Path("outputs")

output_folder.mkdir(exist_ok=True)


# 1. Black Image

black_image = np.zeros(
    (100, 100, 3),
    dtype=np.uint8
)


# 2. Create RGB Image

rgb_image = np.zeros(
    (100, 100, 3),
    dtype=np.uint8
)

# Red region
rgb_image[:50, :50] = [255, 0, 0]

# Green region
rgb_image[:50, 50:] = [0, 255, 0]

# Blue region
rgb_image[50:, :50] = [0, 0, 255]

# Yellow region
rgb_image[50:, 50:] = [255, 255, 0]


# 3. Create Grayscale Image

gray_image = np.random.randint(
    0, 256,
    size=(100, 100),
    dtype=np.uint8
)


# 4. Display Black Image

plt.figure()

plt.imshow(black_image)

plt.title("Black Image")

plt.axis("off")

plt.show()


# 5. Display RGB Image

plt.figure()

plt.imshow(rgb_image)

plt.title("RGB Image")

plt.axis("off")

plt.show()


# 6. Display Grayscale Image

plt.figure()

plt.imshow(gray_image, cmap="gray")

plt.title("Grayscale Image")

plt.colorbar()

plt.show()


# 7. Compare RGB and Grayscale

plt.figure(figsize=(8, 4))

plt.subplot(1, 2, 1)

plt.imshow(rgb_image)

plt.title("RGB Image")

plt.axis("off")


plt.subplot(1, 2, 2)

plt.imshow(gray_image, cmap="gray")

plt.title("Grayscale Image")

plt.axis("off")


plt.tight_layout()

plt.show()


# 8. Save RGB Image

plt.imsave(
    output_folder / "rgb_image.png",
    rgb_image
)

print("RGB image saved!")

print("\nMatplotlib visualization completed!")
