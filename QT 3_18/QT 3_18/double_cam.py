#!/usr/bin/env python3
import sys
import cv2
import threading
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QHBoxLayout, QWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QImage, QPixmap

class CameraThread(threading.Thread):
    def __init__(self, camera_id):
        super().__init__()
        self.camera_id = camera_id
        self.running = True
        self.frame = None
        self.cap = cv2.VideoCapture(camera_id, cv2.CAP_V4L2)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
        
    def run(self):
        while self.running:
            ret, frame = self.cap.read()
            if ret:
                self.frame = frame
                
    def stop(self):
        self.running = False
        self.cap.release()

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("双摄像头")
        self.setGeometry(100, 100, 800, 400)
        
        # 中心部件
        w = QWidget()
        self.setCentralWidget(w)
        layout = QHBoxLayout(w)
        
        # 两个显示标签
        self.label1 = QLabel()
        self.label2 = QLabel()
        for label in [self.label1, self.label2]:
            label.setMinimumSize(320, 240)
            label.setStyleSheet("border:1px solid black")
        layout.addWidget(self.label1)
        layout.addWidget(self.label2)
        
        # 两个摄像头线程
        self.t1 = CameraThread(4)  # 第一个摄像头ID
        self.t2 = CameraThread(2)  # 第二个摄像头ID
        self.t1.start()
        self.t2.start()
        
        # 定时器更新显示
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_frames)
        self.timer.start(30)
        
    def update_frames(self):
        if self.t1.frame is not None:
            rgb = cv2.cvtColor(self.t1.frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb.shape
            img = QImage(rgb.data, w, h, ch*w, QImage.Format_RGB888)
            self.label1.setPixmap(QPixmap.fromImage(img).scaled(self.label1.size(), Qt.KeepAspectRatio))
        
        if self.t2.frame is not None:
            rgb = cv2.cvtColor(self.t2.frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb.shape
            img = QImage(rgb.data, w, h, ch*w, QImage.Format_RGB888)
            self.label2.setPixmap(QPixmap.fromImage(img).scaled(self.label2.size(), Qt.KeepAspectRatio))
    
    def closeEvent(self, event):
        self.t1.stop()
        self.t2.stop()
        self.t1.join()
        self.t2.join()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())