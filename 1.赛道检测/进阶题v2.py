'''

第一版的判断过于死板，因为我们知道，在机器人距离赛道越远的时候，就越要调整使他往中间移动，
因此参考机器人导航的惩罚机制，采用了动态参数的方法。

与第一版不同的是，第二版本选择了动态权重分配的逻辑，
即利用动态权重分配控制向中心和向前移动的优先级。

用当前偏离赛道中线的距离计算 “调整权重”，
距离越远权重越高，单次移动中水平调整的占比越大；
距离越近权重越低，优先保证垂直向前移动。

结果显示，这取得了不错的成果。

'''

import cv2
import numpy as np

def extract_track_area_and_navigate(image_path, start_x, start_y):
    # 1. 读取图像
    image = cv2.imread(image_path)
    if image is None:
        print(f"错误：无法读取图像 {image_path}，请检查路径是否正确")
        return
    
    # 2. 黄色赛道识别（BGR格式，根据实际赛道颜色可微调）
    lower_yellow = np.array([10, 60, 120])
    upper_yellow = np.array([50, 130, 190])
    mask_yellow = cv2.inRange(image, lower_yellow, upper_yellow)
    
    # 3. 形态学去噪（消除小噪声+填补赛道孔洞，确保轮廓完整）
    kernel = np.ones((5, 5), np.uint8)
    mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_OPEN, kernel, iterations=2)  # 去噪
    mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_CLOSE, kernel, iterations=2) # 补洞
    
    # 4. 提取赛道轮廓并计算关键参数（找面积最大的轮廓作为赛道）
    contours, _ = cv2.findContours(mask_yellow, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        print("错误：未检测到黄色赛道，可尝试调整lower_yellow/upper_yellow阈值")
        return
    largest_contour = max(contours, key=cv2.contourArea)
    track_left, track_top, track_width, track_height = cv2.boundingRect(largest_contour)
    track_center_x = track_left + track_width // 2  # 赛道水平中线（目标回归位置）
    max_deviation = track_width // 2  # 最大偏离距离（赛道边缘到中线，用于计算权重）
    
    # 5. 初始化输出图像（绘制赛道、中线、起点）
    output_image = image.copy()
    cv2.drawContours(output_image, [largest_contour], -1, (0, 0, 255), 2)  # 赛道轮廓（红色）
    cv2.line(output_image, (track_center_x, track_top), 
             (track_center_x, track_top + track_height), (0, 255, 0), 2)  # 中线（绿色）
    cv2.putText(output_image, "Track Center", (track_center_x + 5, track_top + 20), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    cv2.circle(output_image, (start_x, start_y), 5, (255, 0, 0), -1)  # 起点（蓝色实心圆）
    cv2.putText(output_image, "Start", (start_x + 5, start_y - 5), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
    
    # 6. 机器人导航核心逻辑（动态权重控制）
    current_x, current_y = start_x, start_y  # 当前位置
    path = [(current_x, current_y)]  # 记录轨迹
    max_steps = 200  # 最大步数（防止无限循环）
    step_count = 0
    target_error = 5  # 到达中线的误差容忍（≤5像素即视为到达）

    while abs(current_x - track_center_x) > target_error and step_count < max_steps:
        step_count += 1
        # 计算当前偏离距离和调整方向
        current_deviation = abs(current_x - track_center_x)
        direction_x = 1 if (track_center_x - current_x) > 0 else -1  # 1=右，-1=左
        
        # 核心：动态权重分配（偏离越远，水平调整权重越高）
        adjust_weight = min((current_deviation / max_deviation) * 0.5 + 0.3, 0.8)  # 0.3~0.8
        forward_weight = 1 - adjust_weight  # 向前权重=1-调整权重
        
        # 分配步长（总步长10像素，按权重分水平/垂直）
        total_step = 10
        step_x = int(adjust_weight * total_step * direction_x)  # 水平步长（向中线）
        step_y = -int(forward_weight * total_step)  # 垂直步长（向上，OpenCV中y减小为上）
        
        # 边界保护：防止移出赛道；前进保护：确保至少向前移动3像素
        next_x = max(track_left, min(current_x + step_x, track_left + track_width))
        next_y = current_y + step_y if abs(step_y) >= 3 else current_y - 3
        
        # 更新位置并记录轨迹
        current_x, current_y = next_x, next_y
        path.append((current_x, current_y))
    
    # 7. 绘制终点和轨迹（到达后再向前移动5步展示稳定状态）
    for _ in range(5):
        current_y -= 10
        path.append((current_x, current_y))
    cv2.circle(output_image, (current_x, current_y), 5, (0, 0, 255), -1)  # 终点（红色实心圆）
    cv2.putText(output_image, "Goal", (current_x + 5, current_y - 5), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
    for i in range(1, len(path)):
        cv2.line(output_image, path[i-1], path[i], (255, 0, 255), 2)  # 轨迹（紫色）
    
    # 8. 显示与保存结果
    cv2.imshow('1. Original Image', image)
    cv2.imshow('2. Yellow Track Mask', mask_yellow)
    cv2.imshow('3. Robot Navigation Path', output_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    cv2.imwrite('robot_navigation_result.jpg', output_image)
    print(f"导航完成！共移动{step_count}步，结果图已保存为 robot_navigation_result.jpg")


extract_track_area_and_navigate('image/lane.jpg', 100, 300)