import cv2 as cv, numpy as np
from ultralytics import YOLO

#this code only takes an image and detects bodies on the image

model_used = YOLO("yolov8x.pt")
chosen_image = input("Chose an image: ")
image = cv.imread(f"Images\{chosen_image}") 

results = model_used(image)

for result in results:
    for box in result.boxes:

        class_id = int(box.cls[0])

        if class_id == 0:

            #how much is the model confident that this is a person
            confidence = float(box.conf[0])

            if confidence > 0:
                #automatically returns the coordinates of the rectangle where the human was detected
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                #to add the detection rectangle
                cv.rectangle(image, (x1,y1), (x2, y2), (255, 0, 0), 2)
                #just to add the confidence 
                cv.putText(image, f"Confidence of: {confidence:.2f}", (x1, y1-10), cv.FONT_HERSHEY_SIMPLEX, 0.4, (255, 0, 0), 1)



cv.imshow("Tracker", image)
cv.waitKey(0)
cv.destroyAllWindows()
