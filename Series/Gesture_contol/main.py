import cv2
import numpy as np
import pyautogui
from hand_engine import HandTracker

# Configuration
w_cam, h_cam = 640, 480
w_scr, h_scr = pyautogui.size()
smoothening = 7
ploc_x, ploc_y = 0, 0

cap = cv2.VideoCapture(0)
cap.set(3, w_cam)
cap.set(4, h_cam)
detector = HandTracker(max_hands=1)

while True:
    success, img = cap.read()
    img = detector.find_hands(img)
    lm_list = detector.get_position(img)

    if len(lm_list) != 0:
        x1, y1 = lm_list[8][1:] # Index finger tip
        x2, y2 = lm_list[12][1:] # Middle finger tip
        
        fingers = detector.fingers_up()

        # 1. Moving Mode: Index finger is up
        if fingers[1] == 1 and fingers[2] == 0:
            # Convert Coordinates to Screen Size
            x3 = np.interp(x1, (0, w_cam), (0, w_scr))
            y3 = np.interp(y1, (0, h_cam), (0, h_scr))
            
            # Smoothen Movement
            cloc_x = ploc_x + (x3 - ploc_x) / smoothening
            cloc_y = ploc_y + (y3 - ploc_y) / smoothening
            
            pyautogui.moveTo(w_scr - cloc_x, cloc_y) # Flip X for mirroring
            ploc_x, ploc_y = cloc_x, cloc_y

        # 2. Clicking Mode: Index and Middle fingers are up and close
        if fingers[1] == 1 and fingers[2] == 1:
            dist = np.hypot(x2 - x1, y2 - y1)
            if dist < 40: # Click threshold
                pyautogui.click()

    cv2.imshow("Gesture Controller", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break