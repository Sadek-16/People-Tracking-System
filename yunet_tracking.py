import cv2 as cv, numpy as np
import sys


# width: 474 / height: 556

import cv2 as cv

while True:
    chosen_image = input("Choose an image: ")

    image = cv.imread(f"Images/{chosen_image}")

    if image is not None:
        break

    print("Invalid image! Please try again.")

print("Image loaded successfully!")

h, w = image.shape[:2]


my_detector = cv.FaceDetectorYN.create(
    model="Models/yunet_model.onnx",
    config="",
    input_size=(w, h),
    score_threshold=0.5,
    nms_threshold=0.5,
    top_k=5000
)

_, faces = my_detector.detect(image)

if faces is not None:
    for face in faces:
        x, y, face_width, face_height = face[:4].astype(int)

        cv.circle(image, (x+5, y+7), int((face_width + face_height)/2), (255, 255, 0), 2)

        confidence = face[14]
        confidence *= 100

        cv.putText(image, f"{confidence:.2f}%", (x-10, y-15), cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)


cv.imshow("Face detection", image)
cv.waitKey(0)
cv.destroyAllWindows()
