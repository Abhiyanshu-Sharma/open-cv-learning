import os

import cv2
import numpy as np

base_dir = os.path.dirname(os.path.abspath(__file__))

img = cv2.imread(os.path.join(base_dir, 'assets', 'basketball.jpg'))
img = cv2.resize(img, (550, 700))

img_edge = cv2.Canny(img, 100, 200)

img_edge_d = cv2.dilate(img_edge, np.ones((3, 3), dtype=np.int8))

img_edge_e = cv2.erode(img_edge_d, np.ones((3, 3), dtype=np.int8))

cv2.imshow('img', img)
cv2.imshow('img_edge', img_edge)
cv2.imshow('img_edge_d', img_edge_d)
cv2.imshow('img_edge_e', img_edge_e)
cv2.waitKey(0)