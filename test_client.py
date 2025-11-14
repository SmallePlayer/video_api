import cv2
import numpy as np
import requests
import datetime


# Глобальные переменные для записи
video_writer = None
segment_start = None

def save_video_segment(frame):
    global video_writer, segment_start
    
    current_time = datetime.datetime.now()
    
    # Создаем новый видеофайл если нужно
    if video_writer is None or (current_time - segment_start).seconds >= 1800:
        if video_writer is not None:
            video_writer.release()
        
        filename = f"video_{current_time.strftime('%Y%m%d_%H%M%S')}.avi"
        fourcc = cv2.VideoWriter_fourcc(*'XVID')
        video_writer = cv2.VideoWriter(filename, fourcc, 20, (frame.shape[1], frame.shape[0]))
        segment_start = current_time
    
    # Записываем кадр
    video_writer.write(frame)



def receive_video_stream(stream_url="http://localhost:8000/video"):
    # Получаем поток с FastAPI сервера
    response = requests.get(stream_url, stream=True)
    
    bytes_data = b""
    for chunk in response.iter_content(chunk_size=1024):
        bytes_data += chunk
        a = bytes_data.find(b'\xff\xd8')  # Начало JPEG
        b = bytes_data.find(b'\xff\xd9')  # Конец JPEG
        
        if a != -1 and b != -1:
            # Извлекаем полный JPEG кадр
            jpg_data = bytes_data[a:b+2]
            bytes_data = bytes_data[b+2:]
            
            # Декодируем JPEG в numpy array
            frame = cv2.imdecode(np.frombuffer(jpg_data, dtype=np.uint8), cv2.IMREAD_COLOR)

            save_video_segment(frame)

            # if frame is not None:
            #     cv2.imshow('Video Stream', frame)
            
            # # Выход по нажатию 'q'
            # if cv2.waitKey(1) & 0xFF == ord('q'):
            #     break
    
    cv2.destroyAllWindows()


if __name__ == "__main__":
    receive_video_stream()