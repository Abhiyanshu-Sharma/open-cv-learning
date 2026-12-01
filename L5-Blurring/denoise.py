import os, cv2

base_dir = os.path.dirname(os.path.abspath(__file__))

img = cv2.imread(os.path.join(base_dir, 'assets', 'cow.jpg'))
img = cv2.resize(img, (550, 460))

k_size = 7

img_blur = cv2.blur(img, (k_size, k_size))
img_gausian_blur = cv2.GaussianBlur(img, (k_size, k_size), 5)
img_median_blur = cv2.medianBlur(img, 7)

cv2.imshow('img', img)
cv2.imshow('img_blur', img_blur)
cv2.imshow('img_gausian_blur', img_gausian_blur)
cv2.imshow('img_median_blur', img_median_blur)
cv2.waitKey(0)