import cv2

def cartoonize(image_path):
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.medianBlur(gray, 5)

    edges = cv2.adaptiveThreshold(gray, 255, 
                                  cv2.ADAPTIVE_THRESH_MEAN_C, 
                                  cv2.THRESH_BINARY, 9, 9)

    color = cv2.bilateralFilter(img, 9, 250, 250)
    cartoon = cv2.bitwise_and(color, color, mask=edges)

    cv2.imshow("Cartoon", cartoon)
    cv2.waitKey(0)


def pencil_sketch(image_path):
    # Đọc ảnh
    img = cv2.imread(image_path)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Làm mờ bằng Gaussian
    blur = cv2.GaussianBlur(gray, (21, 21), 0)

    edges = cv2.Canny(img, 100, 200)

    equalized = cv2.equalizeHist(gray)

    # Chuyển sang sketch (đảo màu chia pixel)
    sketch = cv2.divide(gray, blur, scale=256.0)

    # Hiển thị
    cv2.imshow("Origin", img)
    cv2.imshow("Sketch", sketch)
    cv2.imshow("Test", equalized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Gọi thử
if __name__ == "__main__":
    pencil_sketch("E:\WORK\STUDY\OpenCV\jennie.jpg")
    cartoonize("E:\WORK\STUDY\OpenCV\jennie.jpg")
