import cv2 as cv

while True:
    chosen_image = input("Choose an image: ")

    image = cv.imread(f"Images/{chosen_image}")

    if image is not None:
        break
    print("Invalid image! Please try again.")

print("Image loaded successfully!")

answer = set(['y', 'Y', 'N', 'n'])

while True:
    resize_bool = (input("Do you want to resize the image? [Y/N]: "))

    if (resize_bool.lower() in answer):
        break
if(resize_bool.lower() == 'y'):
    while True:
        i = input("By what factor do you want to scale the image? ")
        i = float(i)
        if (type(i) in (int, float)) and i>0:
            image = cv.resize(image, None, fx=i, fy=i)
            break

h, w = image.shape[:2]


my_detector = cv.FaceDetectorYN.create(
    model="Models/yunet_model.onnx",
    config="",
    input_size=(w, h),
    score_threshold=0.8,
    nms_threshold=0.5,
    top_k=5000
)

_, faces = my_detector.detect(image)

if faces is not None:
    for face in faces:
        x, y, face_width, face_height = face[:4].astype(int)

        center = (x + face_width // 2, y + face_height // 2)
        radius = (face_width + face_height) // 4
        
        cv.circle(image, center, radius, (255, 255, 0), 2)

        confidence = face[14]
        confidence *= 100

        cv.putText(image, f"{confidence:.2f}%", (x-10, y-15), cv.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 2)


cv.imshow("Face detection", image)
cv.waitKey(0)
cv.destroyAllWindows()
