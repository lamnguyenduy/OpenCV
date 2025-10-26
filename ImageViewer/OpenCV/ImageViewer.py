import cv2
import os
import glob

# --- Thư mục chứa ảnh ---
image_folder = r"C:\Users\nguye\OneDrive\Pictures"  # đổi đường dẫn nếu cần
image_files = sorted(glob.glob(os.path.join(image_folder, "*.jpg")) +
                     glob.glob(os.path.join(image_folder, "*.png")) +
                     glob.glob(os.path.join(image_folder, "*.jpeg")))

if not image_files:
    print("Không tìm thấy ảnh trong thư mục.")
    exit()

index = 0
zoom = 1.0

def show_image():
    img = cv2.imread(image_files[index])
    if img is None:
        return
    h, w = img.shape[:2]
    resized = cv2.resize(img, (int(w * zoom), int(h * zoom)))
    cv2.imshow("Image Viewer", resized)

print("Phím: ← → (chuyển ảnh), +/- (zoom), q (thoát)")

while True:
    show_image()
    key = cv2.waitKey(0)

    print("Key pressed:", key)

    if key == ord('q'):
        break
    elif key == 81 or key == ord('a'):  # ←
        index = (index - 1) % len(image_files)
    elif key == 83 or key == ord('d'):  # →
        index = (index + 1) % len(image_files)
    elif key == ord('+') or key == ord('='):
        zoom *= 1.25
    elif key == ord('-') or key == ord('_'):
        zoom /= 1.25
        if zoom < 0.25:
            zoom = 0.25

cv2.destroyAllWindows()
