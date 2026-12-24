# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 15:36:51 2026

@author: Hadi-Jawad
This code will continually ask you to enter the top-left corner of a square
so that it aligns with the face.
Then it will contnually ask you to enter the correct image size (by square pixel
length) so that it correctly crops the face.
At the end, it will ask you if you wish to save the file (as a png).

Next, I plan to make this easier for the user by taking input through the
mouse about the location and size of the face.
"""

import numpy as np
import cv2 as cv
import sys


def rect(orig_img, coords, size):  # function to draw square given coords of
    img = orig_img.copy()             # top-left corner and side-length
    row, col = coords[0], coords[1]
    img[row-2:row, col-2:col+size+2] = [0,0,255]
    img[row+size:row+size+2, col-2:col+size+2] = [0,0,255]
    img[row-2:row+size+2, col-2:col] = [0,0,255]
    img[row-2:row+size+2, col+size:col+size+2] = [0,0,255]
    return img

def cut(img, coords, size):             # function to cut an image and return it
    row, col = coords[0], coords[1]
    new_img = img[row:row+size, col:col+size]
    return new_img

def check_size(coords, size):   # function to check if selected coords/size pair doesn't cross border
    return not (coords[0]+size>length or coords[1]+size>width)
    

orig_img = cv.imread("starry_night.png")  # <------- this is a test image i used
                                          # you can use an image that exists in ur directory
length, width, ch = orig_img.shape

if orig_img is None:   # handle errors in reading image
    sys.exit("Could not read the image.")
    
img = orig_img.copy()  #making a copy preserves the original image
    
cv.imshow("Display window", orig_img)

coords = [length//2, width//2]
size = 50

while True:
    img = rect(orig_img, coords, size)
    cv.imshow("Display window", img)
    print("Are the coords accurate?\nIf not please press \"n\" in the displayed image, then specificy new coords.\nIf yes, press \"y\" in the displayed image.")
    k = cv.waitKey(0)
    if k == ord("y"): break
    elif k== ord("n"):
        try:
            new_coords = [int(x) for x in input("Enter new coords: ").split()]
            if len(new_coords)!=2 or new_coords[0]<0 or new_coords[1]<0:
                print("\n\n>>>>>>>Please enter 2 non-negative coords separated by space!")
                continue
            if not check_size(new_coords, size):
                print("\n\n>>>>>>>The coords you selected are too close to the bottom-right border of the image!")
                continue
            coords = new_coords
        except ValueError:
            print("\n\n>>>>>>>Please enter 2 non-negative coords separated by space!")
    else: print("\n>>>>>>>>>Invalid input!\n\n")
    
    
while True:
    img = rect(orig_img, coords, size)
    cv.imshow("Display window", img)
    print("\n\nIs the crop size accurate?\nIf not please press \"n\" in the displayed image, then specificy a new crop size.\nIf yes, press \"y\" in the displayed image.")
    k = cv.waitKey(0)
    if k == ord("y"): break
    elif k== ord("n"):
        try:
            new_size = int(input(f"Enter new crop size (pixel area; current={size}): "))
            if new_size<=0:
                print("\n\n>>>>>>>Please enter a positive integer!")
                continue
            if not check_size(coords, new_size):
                print("\n\n>>>>>>>>The size you entered crosses the border.\nPlease enter a smaller one.")
                continue
            size = new_size
        except ValueError:
            print("\n\n>>>>>>>Please enter a positive integer")
    else: print("\n>>>>>>>>>Invalid input!\n\n")


print("\n\nDo you wish to save the face image? If yes, press \"s\" in the displayed image and specify a filename. If no, press anything else.")
k = cv.waitKey(0)
if k == ord("s"):
    filename = input("Enter filename: ")
    retval = cv.imwrite(f"{filename}.png", cut(img, coords, size))
    if retval:
        print("Face image saved successfully in current directory!")
    else:
        print("\n\n>>>>>>>>.Error occurred while saving image!")

cv.destroyAllWindows()