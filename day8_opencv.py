import cv2
image=cv2.imread('data/images/sample.jpg')
if image is None:
    print("Error: Could not load image.")
else:
    print("Edge Detection")
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    edged=cv2.Canny(gray,30,150)
    cv2.imshow("Original Image", image)
    cv2.imshow("Gray Image", gray)
    cv2.imshow("Edged Image", edged)
     
    print("Gaussian Blur")
    blur=cv2.GaussianBlur(image,(5,5),0)
    cv2.imshow("Original Image", image)
    cv2.imshow("Blurred Image", blur)
    print(""" brightness and contrast adjustment
    new_pixel=alpha*pixcel+beta
    alpha=contrast control (1.0-3.0)
        beta=brightness control (0-100)
""")
    bright=cv2.convertScaleAbs(image,alpha=1.5,beta=50)
    dark=cv2.convertScaleAbs(image,alpha=1.0,beta=-50)

    cv2.imshow("Original Image", image)
    cv2.imshow("Bright Image", bright)
    cv2.imshow("Dark Image", dark)


     

    print("Flip and Rotate Image") 
    horizontal_flip=cv2.flip(image,1)
    vertical_flip=cv2.flip(image,0)
    both_flip=cv2.flip(image,-1)

    cv2.imshow("Original Image", image)
    cv2.imshow("Horizontal Flip", horizontal_flip)
    cv2.imshow("Vertical Flip", vertical_flip)
    cv2.imshow("Both Flip", both_flip)

    rotated=cv2.rotate(image,cv2.ROTATE_90_COUNTERCLOCKWISE)
    print("original image shape:", image.shape)
    cv2.imshow("Rotated Image", rotated)
    cropped=image[200:400,200:400]
    print("Cropped image shape:", cropped.shape)
    cv2.imshow("Original Image", image)
    cv2.imshow("Cropped Image", cropped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()