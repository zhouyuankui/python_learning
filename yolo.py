import cv2
from ultralytics import YOLO

# 加载训练好的模型
model = YOLO(r"F:\downloadapps\Microsoft edge download\exp-3.pt")

# 打开电脑摄像头
cap = cv2.VideoCapture(0)

while True:
    # 读取摄像头画面
    ret, frame = cap.read()

    if not ret:
        break

    # 使用 YOLO 识别派大星
    results = model(frame, conf=0.4, verbose=False)

    # 绘制识别结果
    image = results[0].plot()

    # 显示画面
    cv2.imshow("Paidaxing Detection", image)

    # 按 Q 键退出
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# 释放摄像头资源
cap.release()
cv2.destroyAllWindows()