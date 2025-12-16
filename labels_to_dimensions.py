import cv2
import os

GSD = 0.0288

IMAGE_DIR = "images"
LABEL_DIR = "labels"

image_name = os.listdir(IMAGE_DIR)[0]
label_name = os.path.splitext(image_name)[0] + ".txt"

img_path = os.path.join(IMAGE_DIR, image_name)
label_path = os.path.join(LABEL_DIR, label_name)

img = cv2.imread(img_path)
h, w, _ = img.shape

with open(label_path, "r") as f:
    lines = f.readlines()

for i, line in enumerate(lines):
    cls, xc, yc, bw, bh = map(float, line.split())

    bw_px = bw * w
    bh_px = bh * h

    x1 = int((xc * w) - bw_px / 2)
    y1 = int((yc * h) - bh_px / 2)
    x2 = int((xc * w) + bw_px / 2)
    y2 = int((yc * h) + bh_px / 2)

    width_m = round(bw_px * GSD, 2)
    height_m = round(bh_px * GSD, 2)

    cv2.rectangle(img, (x1, y1), (x2, y2), (255, 0, 0), 2)
    cv2.putText(
        img,
        f"{width_m}m x {height_m}m",
        (x1, y1 - 10),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.6,
        (0, 255, 255),
        2
    )

cv2.imshow("Annotated Boxes with Real Dimensions", img)
cv2.waitKey(0)
cv2.destroyAllWindows()


