import os
import cv2
import mediapipe as mp
import math
import time
import pyautogui
import urllib.request
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from keyboard_engine import KeyboardEngine
from predictive_text import PredictiveText
from voice_handler import VoiceHandler

def calculate_distance(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def draw_futuristic_ui(img, text_buffer):
    h, w, _ = img.shape
    
    cv2.rectangle(img, (10, 10), (w - 10, h - 10), (255, 150, 0), 2)
    cv2.rectangle(img, (50, 50), (w - 50, 120), (50, 50, 50), cv2.FILLED)
    cv2.rectangle(img, (50, 50), (w - 50, 120), (255, 255, 255), 2)
    
    font = cv2.FONT_HERSHEY_SIMPLEX
    cv2.putText(img, text_buffer[-30:] + "|", (60, 100), font, 1.5, (0, 255, 255), 3)
    
    cv2.putText(img, "AR VIRTUAL KEYBOARD v1.0", (20, 40), font, 0.6, (255, 150, 0), 1)
    cv2.putText(img, "PINCH TO CLICK | SPEAK TO TYPE | WORKS GLOBALLY", (20, h - 20), font, 0.6, (255, 150, 0), 1)

def ensure_model_exists():
    model_path = "hand_landmarker.task"
    if not os.path.exists(model_path):
        print("Downloading MediaPipe Hand Landmarker Model...")
        url = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/1/hand_landmarker.task"
        urllib.request.urlretrieve(url, model_path)
    return model_path

def main():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
    
    model_path = ensure_model_exists()
    
    # Initialize MediaPipe Tasks API for Python 3.12 compatibility
    base_options = python.BaseOptions(model_asset_path=model_path)
    options = vision.HandLandmarkerOptions(base_options=base_options, num_hands=1)
    detector = vision.HandLandmarker.create_from_options(options)
    
    HAND_CONNECTIONS = [(0, 1), (1, 2), (2, 3), (3, 4), (0, 5), (5, 6), (6, 7), (7, 8), 
                        (5, 9), (9, 10), (10, 11), (11, 12), (9, 13), (13, 14), (14, 15), 
                        (15, 16), (13, 17), (17, 18), (18, 19), (19, 20), (0, 17)]
    
    keyboard = KeyboardEngine()
    pt = PredictiveText()
    vh = VoiceHandler()
    
    vh.start_listening()
    
    text_buffer = ""
    current_word = ""
    
    click_threshold = 40
    was_clicked = False
    last_click_time = 0
    cooldown = 0.3
    
    print("Starting AR Keyboard...")
    
    while cap.isOpened():
        success, img = cap.read()
        if not success:
            break
            
        img = cv2.flip(img, 1)
        h, w, c = img.shape
        
        new_voice_text = vh.get_new_text()
        if new_voice_text:
            text_buffer += new_voice_text
            current_word = ""
            pyautogui.write(new_voice_text)
        
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
        detection_result = detector.detect(mp_image)
        
        if detection_result.hand_landmarks:
            hand_landmarks = detection_result.hand_landmarks[0]
            
            # Draw custom hand landmarks since mp.solutions is missing in Python 3.12
            for connection in HAND_CONNECTIONS:
                p1 = hand_landmarks[connection[0]]
                p2 = hand_landmarks[connection[1]]
                cv2.line(img, (int(p1.x * w), int(p1.y * h)), (int(p2.x * w), int(p2.y * h)), (0, 255, 0), 2)
            
            for landmark in hand_landmarks:
                cv2.circle(img, (int(landmark.x * w), int(landmark.y * h)), 4, (255, 0, 0), -1)
                
            index_tip = hand_landmarks[8]
            thumb_tip = hand_landmarks[4]
            
            ix, iy = int(index_tip.x * w), int(index_tip.y * h)
            tx, ty = int(thumb_tip.x * w), int(thumb_tip.y * h)
            
            cv2.circle(img, (ix, iy), 10, (255, 0, 255), cv2.FILLED)
            cv2.circle(img, (ix, iy), 15, (255, 0, 255), 2)
            cv2.circle(img, (tx, ty), 10, (0, 255, 255), cv2.FILLED)
            cv2.line(img, (ix, iy), (tx, ty), (255, 255, 255), 2)
            
            distance = calculate_distance((ix, iy), (tx, ty))
            keyboard.update_hover(ix, iy)
            
            current_time = time.time()
            if distance < click_threshold:
                if not was_clicked and (current_time - last_click_time) > cooldown:
                    was_clicked = True
                    last_click_time = current_time
                    
                    clicked_key = keyboard.process_click(ix, iy)
                    
                    if clicked_key:
                        if clicked_key == "DEL":
                            text_buffer = text_buffer[:-1]
                            current_word = current_word[:-1]
                            pyautogui.press('backspace')
                        elif clicked_key == "SPACE":
                            text_buffer += " "
                            current_word = ""
                            pyautogui.press('space')
                        else:
                            if len(clicked_key) > 1 and clicked_key.strip() != "":
                                for _ in range(len(current_word)):
                                    pyautogui.press('backspace')
                                pyautogui.write(clicked_key.lower())
                                
                                text_buffer = text_buffer[:-len(current_word)] if current_word else text_buffer
                                text_buffer += clicked_key
                                current_word = ""
                            else:
                                pyautogui.write(clicked_key.lower())
                                text_buffer += clicked_key
                                current_word += clicked_key
                                
                        if current_word:
                            suggestions = pt.get_suggestions(current_word)
                            keyboard.update_suggestions(suggestions)
                        else:
                            keyboard.update_suggestions([])
                            
            else:
                was_clicked = False
                keyboard.reset_presses()
                
        else:
            keyboard.update_hover(-1, -1)
            keyboard.reset_presses()
            
        draw_futuristic_ui(img, text_buffer)
        keyboard.draw(img)
        
        cv2.imshow("AR Virtual Keyboard", img)
        
        if cv2.waitKey(1) & 0xFF == 27:
            break
            
    cap.release()
    cv2.destroyAllWindows()
    vh.stop_listening()

if __name__ == "__main__":
    main()
