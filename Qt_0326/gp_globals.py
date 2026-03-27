import threading
from ultralytics import YOLO



#一些全局变量
frame_lock = threading.Lock()
frame_lock2 = threading.Lock()
results_lock = threading.Lock()
frame = None
frame2 = None

model = YOLO("/home/fibo/Desktop/ultralytics-8.4.13/gear.pt")
model2= YOLO("/home/fibo/Desktop/QT/newb.pt")

detection_results = None

running = True

flag = 0 

goodsignal = 0


