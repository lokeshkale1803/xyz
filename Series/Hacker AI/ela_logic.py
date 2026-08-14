import os
from PIL import Image, ImageChops, ImageEnhance

def analyze_ela(image_path, output_path):
    quality = 90
    temp_file = "temp_resaved.jpg"
    
    original = Image.open(image_path).convert('RGB')
    original.save(temp_file, 'JPEG', quality=quality)
    resaved = Image.open(temp_file)

    ela_image = ImageChops.difference(original, resaved)
    
    extrema = ela_image.getextrema()
    max_diff = max([ex[1] for ex in extrema])
    if max_diff == 0: max_diff = 1
    scale = 255.0 / max_diff
    
    ela_image = ImageEnhance.Brightness(ela_image).enhance(scale)
    ela_image.save(output_path)
    
    if os.path.exists(temp_file):
        os.remove(temp_file)
    return True