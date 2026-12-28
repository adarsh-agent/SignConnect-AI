import cv2
image = cv2.imread('data/images/sample.jpg')

if image is None:
     print("Error: Could not load image.")
else:
     resized=cv2.resize(image,(224,224))
     print ("original image shape:", image.shape)
     print("resized image shape:", resized.shape)
     cv2.imshow("Resized Image", resized)
#convert into bgr to rgb
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
success=cv2.imwrite('data/images/sample_gray.jpg',gray)
print("Image written to file-system : ",success)
print("Image shape:", image.shape)
print("Gray Image shape:", gray.shape)

print("show image",cv2.imshow("Image", image))
print("show gray image",cv2.imshow("Gray Image", gray))
cv2.waitKey(0)
cv2.destroyAllWindows()