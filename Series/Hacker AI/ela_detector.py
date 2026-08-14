import cv2
import numpy as np
from PIL import Image, ImageChops
import os

def perform_ela(image_path, quality=90):
    """
    Performs Error Level Analysis (ELA) on an image.
    AI-generated images often have uniform error levels across the frame.
    """
    temp_file = "temp_resaved.jpg"
    ela_result_file = "ela_output.png"

    # 1. Open the original image
    original = Image.open(image_path).convert('RGB')

    # 2. Save it at a specific quality (creates a known compression level)
    original.save(temp_file, 'JPEG', quality=quality)
    resaved = Image.open(temp_file)

    # 3. Calculate the absolute difference between original and resaved
    # Areas with higher 'error' (modifications/AI artifacts) will be brighter
    ela_image = ImageChops.difference(original, resaved)

    # 4. Enhance the scale so the human eye can see the differences
    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    if max_diff == 0:
        max_diff = 1
    scale = 255.0 / max_diff
    
    ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)

    # Cleanup and Return
    ela_image.save(ela_result_file)
    os.remove(temp_file)
    print(f"ELA Analysis complete. File saved as: {ela_result_file}")
    return ela_image

if __name__ == "__main__":
    from PIL import ImageEnhance
    # Provide the path to your image here
    img_path = "your_image.jpg" 
    
    if os.path.exists(img_path):
        perform_ela(img_path)
    else:
        print("Please provide a valid image path.") 