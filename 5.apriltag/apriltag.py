import cv2
import numpy as np

def detect_apriltag():
    # 初始化摄像头
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    # 使用正确的AprilTag检测器创建方式
    dictionary = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_APRILTAG_36h11)
    
    # 创建参数和检测器
    parameters = cv2.aruco.DetectorParameters()
    detector = cv2.aruco.ArucoDetector(dictionary, parameters)
    
    print("开始检测AprilTag，按'q'退出")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            print("无法读取摄像头画面")
            break
        
        # 转换为灰度图
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # 检测AprilTag
        corners, ids, rejected = detector.detectMarkers(gray)
        
        # 如果检测到标签
        if ids is not None and len(ids) > 0:
            # 绘制检测到的标签
            cv2.aruco.drawDetectedMarkers(frame, corners, ids)
            
            # 显示详细信息
            for i in range(len(ids)):
                # 计算中心点
                corner = corners[i][0].astype(int)
                center = corner.mean(axis=0).astype(int)
                
                # 显示标签ID和位置
                cv2.putText(frame, f"ID: {ids[i][0]}", 
                           tuple(center - [0, 20]), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
                cv2.putText(frame, f"Pos: ({center[0]}, {center[1]})", 
                           tuple(center + [0, 20]), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        # 显示检测到的标签数量
        tag_count = len(ids) if ids is not None else 0
        cv2.putText(frame, f"Tags detected: {tag_count}", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        
        # 显示画面
        cv2.imshow('AprilTag Detection', frame)
        
        # 按'q'退出
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    
    # 释放资源
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_apriltag()