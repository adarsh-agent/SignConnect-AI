
# ==================================================
# SIGNCONNECT AI
# DAY 4: NUMPY FUNDAMENTALS
# ==================================================

import numpy as np

print("\n===== DAY 4: NUMPY =====")


# 1. Create 1D Array

arr_1d = np.array([10, 20, 30, 40, 50])

print("1D Array:", arr_1d)


# 2. Create 2D Array

arr_2d = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print("2D Array:")
print(arr_2d)


# 3. Create 3D Array

arr_3d = np.array([
    [[255, 0, 0], [0, 255, 0]],
    [[0, 0, 255], [255, 255, 0]]
])

print("3D Array:")
print(arr_3d)


# 4. Array Properties

print("Shape:", arr_2d.shape)
print("Size:", arr_2d.size)
print("Dimensions:", arr_2d.ndim)
print("Data type:", arr_2d.dtype)


# 5. Special Arrays

zeros = np.zeros((3, 3))
ones = np.ones((3, 3))
full = np.full((2, 3), 255)

print("Zeros:")
print(zeros)

print("Ones:")
print(ones)

print("Full:")
print(full)


# 6. Arange and Random

numbers = np.arange(1, 11)

random_numbers = np.random.randint(
    0, 256, size=(3, 3)
)

print("Range:", numbers)
print("Random:")
print(random_numbers)


# 7. Indexing

print("First element:", arr_1d[0])
print("Last element:", arr_1d[-1])

print("2D element:", arr_2d[1, 2])


# 8. Slicing

print("1D Slice:", arr_1d[1:4])

print("2D Slice:")
print(arr_2d[0:2, 0:2])


# 9. Reshaping

original = np.arange(1, 10)

reshaped = original.reshape(3, 3)

print("Reshaped:")
print(reshaped)


# 10. Mathematical Operations

print("Addition:", arr_1d + 5)
print("Subtraction:", arr_1d - 5)
print("Multiplication:", arr_1d * 2)
print("Division:", arr_1d / 2)


# 11. Aggregation

print("Sum:", np.sum(arr_1d))
print("Mean:", np.mean(arr_1d))
print("Maximum:", np.max(arr_1d))
print("Minimum:", np.min(arr_1d))


# 12. Axis

print("Column Sum:", np.sum(arr_2d, axis=0))
print("Row Sum:", np.sum(arr_2d, axis=1))


print("\nNumPy fundamentals completed!")
