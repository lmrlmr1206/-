import sys
import cv2
from PySide6.QtWidgets import QApplication, QFileDialog, QMessageBox
from PySide6.QtCore import QTimer
from ui_main_window import MainWindow
from detector import Detector
from utils import cv_to_qpixmap, resize_for_display

class AppController(MainWindow):
    def __init__(self):
        super().__init__()
        
        # 初始化检测器
        try:
            self.detector = Detector()
        except Exception as e:
            QMessageBox.critical(self, "错误", f"模型加载失败: {str(e)}")
            sys.exit(1)
            
        self.video_capture = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.process_video_frame)
        
        # 绑定 UI 事件
        self.btn_open_img.clicked.connect(self.handle_image_detect)
        self.btn_open_video.clicked.connect(self.handle_video_detect)
        self.btn_open_camera.clicked.connect(self.handle_camera_detect)
        self.btn_stop.clicked.connect(self.stop_all)
        self.conf_slider.valueChanged.connect(self.handle_conf_change)

    def handle_conf_change(self):
        conf = self.conf_slider.value() / 100.0
        self.conf_label.setText(f"{conf:.2f}")

    def stop_all(self):
        self.timer.stop()
        if self.video_capture:
            self.video_capture.release()
            self.video_capture = None
        self.display_label.clear()
        self.display_label.setText("检测已停止")
        self.stats_label.setText("统计: 等待运行...")

    def handle_image_detect(self):
        self.stop_all()
        file_path, _ = QFileDialog.getOpenFileName(self, "选择图片", "", "Images (*.jpg *.png *.jpeg)")
        if file_path:
            img = cv2.imread(file_path)
            if img is not None:
                self.run_detection(img)

    def handle_video_detect(self):
        self.stop_all()
        file_path, _ = QFileDialog.getOpenFileName(self, "选择视频", "", "Videos (*.mp4 *.avi)")
        if file_path:
            self.video_capture = cv2.VideoCapture(file_path)
            self.timer.start(30) # 约 33 FPS

    def handle_camera_detect(self):
        self.stop_all()
        self.video_capture = cv2.VideoCapture(0)
        if not self.video_capture.isOpened():
            QMessageBox.warning(self, "警告", "无法打开摄像头!")
            return
        self.timer.start(30)

    def process_video_frame(self):
        if self.video_capture and self.video_capture.isOpened():
            ret, frame = self.video_capture.read()
            if ret:
                self.run_detection(frame)
            else:
                self.stop_all()
                QMessageBox.information(self, "提示", "视频播放结束")

    def run_detection(self, frame):
        # 执行检测
        conf = self.conf_slider.value() / 100.0
        annotated_frame, stats = self.detector.detect(frame, conf=conf)
        
        # 画面适配显示
        label_w = self.display_label.width()
        label_h = self.display_label.height()
        display_frame = resize_for_display(annotated_frame, label_w, label_h)
        
        # 设置显示
        pixmap = cv_to_qpixmap(display_frame)
        self.display_label.setPixmap(pixmap)
        self.update_stats(stats)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    # 使用 WindowsVista 风格让 UI 在 Windows 上更好看
    app.setStyle("WindowsVista")
    window = AppController()
    window.show()
    sys.exit(app.exec())
