import os
import threading

from ultralytics import YOLO

#一些全局变量
frame_lock = threading.Lock()
results_lock = threading.Lock()
frame = None

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "gear.pt")

model = YOLO(model_path)

detection_results = None

running = True
