'''

第一版代码，直接基于基础代码进行修改，
首先通过第一问提取出来的bgr上下界填充进去创建黄色掩码，并进行形态学进行迭代去噪
确定赛道路线后无策略的向中间移动，基本路径为45°行走，但是判断不太妙，只是基本实现了相关功能

总结逻辑为：
“能往前就往前，只有偏得比较多的时候才稍微调一下回中线，而且每次只调 10 像素，绝不影响向前走”
'''


import cv2
import numpy as np

def daohang(image_path, start_x, start_y):
    # 读取图像
    image = cv2.imread(image_path)
    
    # 定义黄色的范围 (BGR格式)
    lower_yellow = np.array([10, 60, 120])
    upper_yellow = np.array([50, 130, 190])

    # 创建黄色掩码
    mask_yellow = cv2.inRange(image, lower_yellow, upper_yellow)
    
    # 形态学迭代去噪
    kernel = np.ones((5, 5), np.uint8)
    mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_OPEN, kernel, iterations=2)
    mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_CLOSE, kernel, iterations=2)
    
    # 寻找轮廓
    contours, _ = cv2.findContours(mask_yellow, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    largest_contour = max(contours, key=cv2.contourArea)
    
    # 计算确定赛道范围
    x, y, w, h = cv2.boundingRect(largest_contour)
    track_center_x = x + w // 2  # 赛道中线x坐标
    
    # 赛道和中线
    output_image = image.copy()
    cv2.drawContours(output_image, [largest_contour], -1, (0, 0, 255), 2)
    cv2.line(output_image, (track_center_x, y), (track_center_x, y + h), (0, 255, 0), 2)
    cv2.putText(output_image, "middle of the road", (track_center_x + 5, y + 20), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    
    # 机器人导航
    current_x, current_y = start_x, start_y
    path = [(current_x, current_y)]  # 记录路径
    
    # 绘制startpoint
    cv2.circle(output_image, (current_x, current_y), 5, (255, 0, 0), -1)
    cv2.putText(output_image, "start point", (current_x + 5, current_y - 5), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)
    
    # 导航到赛道中线
    max_steps = 60
    step_count = 0
    
    while abs(current_x - track_center_x) > 5 and step_count < max_steps:
        step_count += 1
        delta_x = track_center_x - current_x
        
        # 优化移动策略v1：每次移动优先向上，同时根据需要向右调整
        # 计算需要的水平调整量
        adjust_x = 0
        if abs(delta_x) > 10:
            adjust_x = 10 if delta_x > 0 else -10  # 可以向左调整以加快回归
        
        # 优先向上移动，同时进行必要的水平调整
        next_x = current_x + adjust_x
        next_y = current_y - 10  # 始终向上移动
        
        # 确保不会移出赛道
        if next_x < x:
            next_x = x
        elif next_x > x + w:
            next_x = x + w
        
        # 更新位置并记录路径
        current_x, current_y = next_x, next_y
        path.append((current_x, current_y))
     
    # 到达中线后继续向上移动
    for _ in range(5):
        current_y -= 10
        path.append((current_x, current_y))
    
    # 终点
    cv2.circle(output_image, (current_x, current_y), 5, (0, 0, 255), -1)
    cv2.putText(output_image, "goal", (current_x + 5, current_y - 5), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
    
    # 路径
    for i in range(1, len(path)):
        cv2.line(output_image, path[i-1], path[i], (255, 0, 255), 2)

    cv2.imshow('yuantu', image)
    cv2.imshow('yellow yanma', mask_yellow)
    cv2.imshow('navigate', output_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    cv2.imwrite('resultv1.jpg', output_image)

daohang('image/lane.jpg', 100, 300) 

    