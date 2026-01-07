import pyautogui
import time
from PIL import Image, ImageEnhance


img = Image.open("image.png")


width, height = img.size

print(f"Image width: {width} pixels")
print(f"Image height: {height} pixels")

ratio = width/height

x1 = 1140
y1 = 440


x2 = 1650
y2 = 820


scr_width = x2-x1
scr_height = y2-y1

new_width = 50
new_height = min(round(50*ratio),scr_height)

resized_img = img.resize((new_width, new_height), Image.LANCZOS)

resized_img.save("resized_image.png")

bw_img = resized_img.convert('L') 

enhancer = ImageEnhance.Brightness(bw_img)
bw_img = enhancer.enhance(0.5)

bw_img.save("bbc.png")


pixel_values = list(bw_img.getdata())
print(pixel_values[:10])

width, height = bw_img.size

print(f"Image width: {width} pixels")
print(f"Image height: {height} pixels")

count =0 

x_incr=0
y_incr=0

for y in range(height):
    x_incr=0
    for x in range(width):
        pixel = pixel_values[count]
        count+=1
        x_incr+=6
        
        if True:
            if pixel<50:
                pyautogui.click(x=x1+x+x_incr, y=y1+y+y_incr)
    
                
    y_incr+=6



