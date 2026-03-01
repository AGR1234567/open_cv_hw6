import cv2
import os
from PIL import Image

images='C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images'
os.chdir(images)

for i in os.listdir('.'):
    img=Image.open(os.path.join(images,i))
    #cv2.imshow('Image', img)
    cv2.waitKey(0)
    img_resized=img.resize((400,300),Image.Resampling.LANCZOS)
    #cv2.imshow('Image Resized', img_resized)
    img_resized.save(i,'JPEG',quality=100)
    cv2.waitKey(0)