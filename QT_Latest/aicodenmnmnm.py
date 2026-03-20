#!/usr/bin/env python3
import sys
import cv2
import threading
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QHBoxLayout, QWidget
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QImage, QPixmap

class CameraThread(threading.Thread):
    def __init__(self, camera_id, label):
        super().__init__()
        self.camera_id = camera_id
        self.label = label
        self.cap = cv2.VideoCapture(camera_id, cv2.CAP_V4L2)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.running = True
        self.frame = None
        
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
        
        widget = QWidget()
        self.setCentralWidget(widget)
        layout = QHBoxLayout(widget)
        
        # 创建两个显示标签
        self.label1 = QLabel()
        self.label2 = QLabel()
        self.label1.setMinimumSize(320, 240)
        self.label2.setMinimumSize(320, 240)
        self.label1.setStyleSheet("border: 1px solid black")
        self.label2.setStyleSheet("border: 1px solid black")
        layout.addWidget(self.label1)
        layout.addWidget(self.label2)
        
        # 创建两个独立线程
        self.thread1 = CameraThread(2, self.label1)  # 修改这里的ID
        self.thread2 = CameraThread(4, self.label2)  # 修改这里的ID
        self.thread1.start()
        self.thread2.start()
        
        # 显示定时器
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_displays)
        self.timer.start(30)
    
    def update_displays(self):
        # 更新第一个摄像头画面
        if self.thread1.frame is not None:
            rgb = cv2.cvtColor(self.thread1.frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb.shape
            img = QImage(rgb.data, w, h, ch * w, QImage.Format_RGB888)
            self.label1.setPixmap(QPixmap.fromImage(img).scaled(self.label1.size(), Qt.KeepAspectRatio))
        
        # 更新第二个摄像头画面
        if self.thread2.frame is not None:
            rgb = cv2.cvtColor(self.thread2.frame, cv2.COLOR_BGR2RGB)
            h, w, ch = rgb.shape
            img = QImage(rgb.data, w, h, ch * w, QImage.Format_RGB888)
            self.label2.setPixmap(QPixmap.fromImage(img).scaled(self.label2.size(), Qt.KeepAspectRatio))
    
    def closeEvent(self, event):
        self.thread1.stop()
        self.thread2.stop()
        self.thread1.join()
        self.thread2.join()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())