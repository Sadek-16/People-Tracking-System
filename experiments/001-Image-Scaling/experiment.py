# -*- coding: utf-8 -*-
"""
Created on Thu Dec 31 13:30:23 2026

@author: Hadi-Jawad

>>>>> NOTE: The use of the YuNet Face Detection Model is temporary as we later
>>>>> decided to switch to the YOLO model.

"""

from pathlib import Path
import cv2 as cv
import sys


root = Path(__file__).resolve().parents[2]
img = cv.imread(str(root / "Images" / "MESSI.jpg"))

if img is None:   # handle errors in reading image
    sys.exit("Could not read the image.")

cv.imshow("Display window", img)
dim = img.shape[1::-1]  # YuNet handles dimensions in (width, length) tuples
#print(dim)

detector = cv.FaceDetectorYN.create(str(root / "Models" / "face_detection_yunet_2026may.onnx"), "", dim)

# Here I am testing the model outputs and their types and shapes
test = detector.detect(img)
print(type(test))
print(test)
print(detector.getScoreThreshold())  # Default threshold is 0.899

print()

# Learning how YuNet functions work:
#help(detector.detect)
#help(detector.getScoreThreshold)
#help(cv.FaceDetectorYN)

# =============================================================================
'''
This loop tests how different score thresholds (cands) yield different outputs,
and checks which score threshold is generally the best.
'''

cands = [0.95, 0.9, 0.8, 0.7, 0.5, 0.3]
for i in cands:
    detector.setScoreThreshold(i)
    test = detector.detect(img)
    print(test)
    print()
# =============================================================================


# =============================================================================
'''
This loop tests how resizing the image affects the output of the detector.
It tests the output of different resizing factors (1,2,3,4) on different
score thresholds (cands).
'''

cands = [0.9, 0.8, 0.7, 0.5, 0.3]
for cand in cands:
    detector.setScoreThreshold(cand)
    print(f">>>>>Threshold = {cand}:\n\n\n\n")
    for i in range(1, 5):
        print(f"Resize factor: {i}")
        resized_img = cv.resize(img, None, fx=i, fy=i)
        new_dim = tuple([x*i for x in dim])
        detector.setInputSize(new_dim)
        test = detector.detect(resized_img)
        print(test,end="\n\n")
    print("-"*75)
# =============================================================================


cv.waitKey(0)
cv.destroyAllWindows()