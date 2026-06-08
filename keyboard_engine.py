import cv2
import numpy as np

class Key:
    def __init__(self, x, y, w, h, text):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.text = text
        self.is_pressed = False
        self.is_hovered = False
        
        self.color_default = (200, 100, 0)
        self.color_hovered = (255, 200, 0)
        self.color_pressed = (255, 255, 255)
        self.color_text = (255, 255, 255)

    def draw(self, img, alpha=0.5):
        if self.is_pressed:
            color = self.color_pressed
            alpha = 0.8
        elif self.is_hovered:
            color = self.color_hovered
            alpha = 0.6
        else:
            color = self.color_default
            
        overlay = img.copy()
        
        cv2.rectangle(overlay, (self.x, self.y), (self.x + self.w, self.y + self.h), color, cv2.FILLED)
        cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)
        
        thickness = 3 if self.is_hovered or self.is_pressed else 1
        cv2.rectangle(img, (self.x, self.y), (self.x + self.w, self.y + self.h), color, thickness)
        
        font = cv2.FONT_HERSHEY_DUPLEX
        font_scale = 0.8 if len(self.text) > 1 else 1.0
        text_thickness = 2
        text_size = cv2.getTextSize(self.text, font, font_scale, text_thickness)[0]
        
        text_x = self.x + (self.w - text_size[0]) // 2
        text_y = self.y + (self.h + text_size[1]) // 2
        
        cv2.putText(img, self.text, (text_x, text_y), font, font_scale, self.color_text, text_thickness)

class KeyboardEngine:
    def __init__(self):
        self.keys = []
        self.layout = [
            ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
            ["A", "S", "D", "F", "G", "H", "J", "K", "L"],
            ["Z", "X", "C", "V", "B", "N", "M", "DEL", "SPACE"]
        ]
        self.suggestions = []
        self._init_keys()
        
    def _init_keys(self):
        start_x = 50
        start_y = 250
        key_w = 60
        key_h = 60
        spacing = 15
        
        for i, row in enumerate(self.layout):
            row_start_x = start_x + (i * 30)
            
            current_x = row_start_x
            for key_text in row:
                w = key_w
                if key_text == "SPACE":
                    w = key_w * 4
                elif key_text == "DEL":
                    w = int(key_w * 1.5)
                
                self.keys.append(Key(current_x, start_y + i * (key_h + spacing), w, key_h, key_text))
                current_x += w + spacing

        self.suggestion_keys = [
            Key(start_x + i * 200, start_y - 80, 180, 50, "") for i in range(3)
        ]

    def update_suggestions(self, suggestions):
        self.suggestions = suggestions
        for i, key in enumerate(self.suggestion_keys):
            if i < len(suggestions):
                key.text = suggestions[i]
            else:
                key.text = ""

    def draw(self, img):
        for key in self.keys:
            key.draw(img)
            
        for key in self.suggestion_keys:
            if key.text:
                key.draw(img)

    def update_hover(self, x, y):
        for key in self.keys + self.suggestion_keys:
            if key.text and key.x < x < key.x + key.w and key.y < y < key.y + key.h:
                key.is_hovered = True
            else:
                key.is_hovered = False

    def process_click(self, x, y):
        for key in self.keys:
            if key.x < x < key.x + key.w and key.y < y < key.y + key.h:
                key.is_pressed = True
                return key.text
        
        for key in self.suggestion_keys:
            if key.text and key.x < x < key.x + key.w and key.y < y < key.y + key.h:
                key.is_pressed = True
                return key.text + " "
                
        return None
        
    def reset_presses(self):
        for key in self.keys + self.suggestion_keys:
            key.is_pressed = False
