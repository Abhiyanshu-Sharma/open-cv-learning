import os, cv2

base_dir = os.path.dirname(os.path.abspath(__file__))

img = cv2.imread(os.path.join(base_dir, 'assets', 'dog.jpg'))

resized_img = cv2.resize(img, (640, 480))

print(img.shape)
print(resized_img.shape)


cv2.imshow('img', img)
cv2.imshow('resized_img', resized_img)
cv2.waitKey(0)