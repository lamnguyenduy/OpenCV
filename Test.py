import cv2

# Đọc ảnh
img = cv2.imread("jennie.jpg")

# Hiển thị ảnh
cv2.imshow("Origin", img)
cv2.waitKey(0)   # chờ phím bất kỳ
cv2.destroyAllWindows()

# Ghi ảnh ra file khác
cv2.imwrite("jennie_copy.jpg", img)

# Resize
resized = cv2.resize(img, (600, 400))

cv2.imshow("Resized", resized)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Crop (cắt ảnh)
crop = resized[50:550, 50:350]

# Vẽ hình chữ nhật
cv2.rectangle(crop, (10, 10), (30, 30), (0, 255, 0), 1)

# Vẽ chữ
cv2.putText(crop, "Hello OpenCV", (20, 20),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 0), 1)

cv2.imshow("Edited", crop)
cv2.waitKey(0)
cv2.destroyAllWindows()

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

cv2.imshow("Grayscale", gray)
cv2.imshow("HSV", hsv)
cv2.waitKey(0)
cv2.destroyAllWindows()