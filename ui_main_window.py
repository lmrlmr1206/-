from PySide6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QPushButton, QLabel, QSlider, QFrame, QFileDialog, 
                             QStatusBar, QGroupBox)
from PySide6.QtCore import Qt, Signal, QTimer
from PySide6.QtGui import QFont

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("YOLOv11 行人与车辆检测系统")
        self.resize(1100, 800)
        
        # 设置全局字体
        self.setFont(QFont("Microsoft YaHei", 10))
        
        # 主窗口中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # --- 1. 左侧侧边栏 (控制区) ---
        sidebar = QFrame()
        sidebar.setFixedWidth(250)
        sidebar.setFrameShape(QFrame.StyledPanel)
        sidebar.setStyleSheet("background-color: #f8f9fa;")
        sidebar_layout = QVBoxLayout(sidebar)
        
        # 标题
        title_label = QLabel("控制面板")
        title_label.setFont(QFont("Microsoft YaHei", 14, QFont.Bold))
        title_label.setAlignment(Qt.AlignCenter)
        sidebar_layout.addWidget(title_label)
        
        # 模型加载组
        model_group = QGroupBox("模型配置")
        model_vbox = QVBoxLayout(model_group)
        self.btn_load_model = QPushButton("切换模型")
        model_vbox.addWidget(self.btn_load_model)
        sidebar_layout.addWidget(model_group)
        
        # 文件操作组
        file_group = QGroupBox("媒体操作")
        file_vbox = QVBoxLayout(file_group)
        self.btn_open_img = QPushButton("检测图片")
        self.btn_open_video = QPushButton("检测视频")
        self.btn_open_camera = QPushButton("开启摄像头")
        self.btn_stop = QPushButton("停止检测")
        file_vbox.addWidget(self.btn_open_img)
        file_vbox.addWidget(self.btn_open_video)
        file_vbox.addWidget(self.btn_open_camera)
        file_vbox.addWidget(self.btn_stop)
        sidebar_layout.addWidget(file_group)
        
        # 参数调节组
        param_group = QGroupBox("参数调节")
        param_vbox = QVBoxLayout(param_group)
        param_vbox.addWidget(QLabel("置信度: "))
        self.conf_slider = QSlider(Qt.Horizontal)
        self.conf_slider.setMinimum(0)
        self.conf_slider.setMaximum(100)
        self.conf_slider.setValue(25)
        self.conf_label = QLabel("0.25")
        self.conf_label.setAlignment(Qt.AlignCenter)
        param_vbox.addWidget(self.conf_slider)
        param_vbox.addWidget(self.conf_label)
        sidebar_layout.addWidget(param_group)
        
        sidebar_layout.addStretch()
        main_layout.addWidget(sidebar)
        
        # --- 2. 右侧展示区 ---
        display_frame = QFrame()
        display_layout = QVBoxLayout(display_frame)
        
        self.display_label = QLabel("请加载素材开始检测")
        self.display_label.setAlignment(Qt.AlignCenter)
        self.display_label.setStyleSheet("background-color: #000; color: #fff; border-radius: 10px;")
        display_layout.addWidget(self.display_label)
        
        main_layout.addWidget(display_frame, stretch=1)
        
        # --- 3. 状态栏 (统计信息) ---
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.stats_label = QLabel("统计: 等待运行...")
        self.status_bar.addPermanentWidget(self.stats_label)

    def update_stats(self, counts):
        text = "统计: " + " | ".join([f"{k}: {v}" for k, v in counts.items()])
        self.stats_label.setText(text)
