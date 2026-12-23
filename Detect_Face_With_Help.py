# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 15:36:51 2026

@author: Hadi-Jawad
"""

import numpy as np
import cv2 as cv
import sys


def rect(orig_img, coords, size=50):
    img = orig_img.copy()
    row, col = coords[0], coords[1]
    img[row:row+2, col:col+size+1] = [0,0,255]
    img[row+size-1:row+size+1, col:col+size+1] = [0,0,255]
    img[row:row+size+1, col:col+2] = [0,0,255]
    img[row:row+size+1, col+size-1:col+size+1] = [0,0,255]
    return img

def cut(img, coords, size):
    row, col = coords[0], coords[1]
    new_img = img[row+2:row+size-2, col+2:col+size-2]
    return new_img
    

orig_img = cv.imread("messi5.jpg")  # <------- this is a test image i used
img = orig_img.copy()               # you can use an image that exists in ur directory

if img is None:
    sys.exit("Could not read the image.")
    
cv.imshow("Display window", orig_img)

coords = [int(x) for x in input("Enter top left pixel coords of face separated by a space (row column): ").split()]
size = 50

while True:
    img = rect(orig_img, coords)
    cv.imshow("Display window", img)
    print("Are the coords accurate?\nIf not please press \"n\" in the displayed image, then specificy new coords.\nIf yes, press \"y\" in the displayed image.")
    k = cv.waitKey(0)
    if k == ord("y"): break
    elif k== ord("n"):
        coords = [int(x) for x in input("Enter new coords: ").split()]
    else: print("\n>>>>>>>>>Invalid input!\n\n")
    
    
while True:
    img = rect(orig_img, coords, size)
    cv.imshow("Display window", img)
    print("\n\nIs the crop size accurate?\nIf not please press \"n\" in the displayed image, then specificy a new crop size.\nIf yes, press \"y\" in the displayed image.")
    k = cv.waitKey(0)
    if k == ord("y"): break
    elif k== ord("n"):
        size = int(input(f"Enter new crop size (pixel area; current={size}): "))
    else: print("\n>>>>>>>>>Invalid input!\n\n")


print("\n\nDo you wish to save the face image? If yes, press \"s\" in the displayed image and specify a filename. If no, press anything else.")
k = cv.waitKey(0)
if k == ord("s"):
    filename = input("Enter filename: ")
    cv.imwrite(f"{filename}.png", cut(img, coords, size))
    print("Face image saved successfully in current directory!")

cv.destroyAllWindows()