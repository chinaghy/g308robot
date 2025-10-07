import cv2
import numpy as np
 
def extract_track_area(image_path):

    image = cv2.imread(image_path)
    
    #定义黄色的范围          [bb, ggg, rrr]
    lower_yellow = np.array([10,  60, 120])
    upper_yellow = np.array([50, 130, 190])
    # lower_yellow = np.array([10,  60, 120])
    # upper_yellow = np.array([50, 130, 190])

    mask_yellow = cv2.inRange(image, lower_yellow, upper_yellow)
    #形态学去噪
    kernel = np.ones((5, 5), np.uint8)
    mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_OPEN, kernel)
    contours, _ = cv2.findContours(mask_yellow, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    #在原图上绘制轮廓
    output_image = image.copy()
    cv2.drawContours(output_image, contours, -1, (0, 0, 255), 2)
 
    cv2.imshow('Original Image', image)
    cv2.imshow('Yellow Mask', mask_yellow)
    cv2.imshow('Detected Track Area', output_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite('output_image.jpg', output_image)

extract_track_area('image\lane.jpg')