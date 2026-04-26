import cv2
from PySide6.QtGui import QImage, QPixmap

def cv_to_qpixmap(cv_img):
    """
    将 OpenCV 的 BGR 图像转换为 PySide6 的 QPixmap
    """
    if cv_img is None:
        return QPixmap()
    
    # BGR -> RGB
    rgb_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)
    h, w, ch = rgb_image.shape
    bytes_per_line = ch * w
    
    # 创建 QImage
    qt_image = QImage(rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888)
    
    # 转换为 QPixmap
    return QPixmap.fromImage(qt_image)

def resize_for_display(cv_img, max_w, max_h):
    """
    保持宽高比缩放图片以适应显示区域
    """
    h, w = cv_img.shape[:2]
    ratio = min(max_w/w, max_h/h)
    new_w, new_h = int(w*ratio), int(h*ratio)
    return cv2.resize(cv_img, (new_w, new_h))
