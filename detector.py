import cv2
from ultralytics import YOLO

class Detector:
    def __init__(self, model_path="yolo11n.pt"):
        """
        初始化检测器
        :param model_path: 模型路径，默认下载 yolo11n.pt
        """
        self.model = YOLO(model_path)
        # 目标类别: 行人(0), 自行车(1), 汽车(2), 摩托车(3), 公交车(5), 卡车(7)
        self.target_classes = [0, 1, 2, 3, 5, 7]
        self.class_names = {
            0: "Pedestrian",
            1: "Bicycle",
            2: "Car",
            3: "Motorcycle",
            5: "Bus",
            7: "Truck"
        }

    def detect(self, frame, conf=0.25):
        """
        对单帧图像进行检测
        :param frame: OpenCV 格式的图片 (BGR)
        :param conf: 置信度阈值
        :return: (检测后的图片, 统计信息)
        """
        results = self.model.predict(
            source=frame,
            conf=conf,
            classes=self.target_classes,
            verbose=False
        )

        result = results[0]
        # 绘制检测框
        annotated_frame = result.plot()
        
        # 统计数量
        counts = {name: 0 for name in self.class_names.values()}
        if result.boxes:
            for box in result.boxes:
                cls_id = int(box.cls[0])
                if cls_id in self.class_names:
                    name = self.class_names[cls_id]
                    counts[name] += 1

        return annotated_frame, counts

if __name__ == "__main__":
    # 简单测试脚本
    detector = Detector()
    test_img = cv2.imread("test.jpg") # 需准备一张测试图
    if test_img is not None:
        res_img, stats = detector.detect(test_img)
        print("检测统计:", stats)
        cv2.imshow("Result", res_img)
        cv2.waitKey(0)
    else:
        print("未找到测试图片 test.jpg")
