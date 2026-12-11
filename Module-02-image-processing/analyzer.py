import cv2
MIN_WIDTH = 800
MIN_HEIGHT = 600
DARK_LIMIT = 80
BRIGHT_LIMIT = 220
CONTRAST_LIMIT = 100

def measure_image(img):
    """Get 4 numbers from the image: width, height, brightness, contrast"""
    height, width = img.shape[:2]
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    brightness = gray.mean()
    contrast = int(gray.max()) - int(gray.min())
    return width, height, brightness,contrast
def analyze_image(img):
    """Look at the number and make a list of problems"""
    width, height, brightness, contrast = measure_image(img)

    problems = []
    tips = []

    if width < MIN_WIDTH or height < MIN_HEIGHT:
        problems.append("Low resolution (image is too small)")
        tips.append("Take the photo again in a well-lit place.")
    if brightness < DARK_LIMIT:
        problems.append("Dark (image is too dark)")
        tips.append("Take the photo again in a well-lit place.")
    elif brightness > BRIGHT_LIMIT:
        problems.append("Over-bright (image is too bright)")
        tips.append("Turn off the flash and avoid direct strong light.")
    if contrast < CONTRAST_LIMIT:
        problems.append("Low contrast (text is not clearly visible)")
        tips.append("Take the photo in good light or increase the contrast.")

    return width, height, brightness, contrast, problems, tips 