import cv2

cap = cv2.VideoCapture(0)

def capture():
        if not cap.isOpened():
            print("Ошибка: не удалось открыть камеру")
            return "Error: off camera"

        ret, frame = cap.read()

        if ret:
            return frame 
        elif ret == False:
            return "Error: none ret"
    
def end_capture():
    cap.release()
