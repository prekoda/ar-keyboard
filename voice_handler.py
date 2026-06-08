import speech_recognition as sr
import threading
import queue

class VoiceHandler:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.text_queue = queue.Queue()
        self.is_listening = False
        self.stop_listening_fn = None
        
        try:
            self.microphone = sr.Microphone()
        except OSError:
            self.microphone = None

    def start_listening(self):
        if self.is_listening or self.microphone is None:
            return
        
        self.is_listening = True
        
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
        except Exception:
            self.is_listening = False
            return

        self.stop_listening_fn = self.recognizer.listen_in_background(
            self.microphone, self._callback
        )

    def stop_listening(self):
        if self.stop_listening_fn:
            self.stop_listening_fn(wait_for_stop=False)
            self.is_listening = False

    def _callback(self, recognizer, audio):
        try:
            text = recognizer.recognize_google(audio)
            self.text_queue.put(text)
        except sr.UnknownValueError:
            pass
        except sr.RequestError:
            pass

    def get_new_text(self):
        new_text = []
        while not self.text_queue.empty():
            new_text.append(self.text_queue.get())
        
        if new_text:
            return " " + " ".join(new_text) + " "
        return ""

if __name__ == "__main__":
    import time
    vh = VoiceHandler()
    vh.start_listening()
    time.sleep(5)
    vh.stop_listening()
    print("Recognized:", vh.get_new_text())
