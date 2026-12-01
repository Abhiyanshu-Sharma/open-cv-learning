import os, cv2

base_dir = os.path.dirname(os.path.abspath(__file__))

img = cv2.imread(os.path.join(base_dir, 'assets', 'freelance.jpg'))
img = cv2.resize(img, (650, 500))

k_size = 7

img_gausian_blur = cv2.GaussianBlur(img, (k_size, k_size), 5)

cv2.imshow('img', img)
cv2.imshow('img_gausian_blur', img_gausian_blur)
cv2.waitKey(0)