import os, cv2

base_dir = os.path.dirname(os.path.abspath(__file__))

img = cv2.imread(os.path.join(base_dir, 'assets', 'bird.jpg'))
img = cv2.resize(img, (647, 640))

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

cv2.imshow('img', img)
cv2.imshow('img_rgb', img_rgb)
cv2.imshow('img_grey', img_grey)
cv2.imshow('img_hsv', img_hsv)
cv2.waitKey(0)