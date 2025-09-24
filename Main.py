import cv2
import numpy as np

img = cv2.imread('box.png')
edges = cv2.Canny(img, 10, 20)

cv2.imshow('Original Image', img)
cv2.imshow('Edged Image', edges)
median = cv2.medianBlur(img, 15)
cv2.imshow('Median Blurring', median)
borderedImage = cv2.copyMakeBorder(img, 10, 10, 10, 10, cv2.BORDER_REFLECT, value = 1)

cv2.imshow("Bordered Image", borderedImage)
cv2.waitKey(0)
cv2.destroyAllWindows()
