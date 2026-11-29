import os, cv2

base_dir = os.path.dirname(os.path.abspath(__file__))

img = cv2.imread(os.path.join(base_dir, 'assets', 'dog.jpg'))

print(img.shape)

# img[height from: height to, width from: width to]
cropped_img = img[60:450, 20:420]

cv2.imshow('img', img)
cv2.imshow('cropped_img', cropped_img)
cv2.waitKey(0)