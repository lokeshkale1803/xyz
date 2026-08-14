import cv2
import mediapipe as mp
# Add these two lines specifically:
import mediapipe.solutions.hands as mp_hands
import mediapipe.solutions.drawing_utils as mp_drawing

# Now use the new variable names:
capture_hand = mp_hands.Hands()
drawing_option = mp_drawing

camera = cv2.VideoCapture(0) 

while True:
    _, image = camera.read()
    if not _:
        break
        
    cv2.imshow("Hand movement video capture", image)
    
    key = cv2.waitKey(1)
    if key == 27: 
        break

camera.release()
cv2.destroyAllWindows()