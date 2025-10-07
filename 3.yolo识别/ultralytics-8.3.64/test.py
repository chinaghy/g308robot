from ultralytics import YOLO

# 加载模型
model = YOLO("yolo11n.pt")

# 查看模型结构
print(model)

# 查看模型配置
print(model.yaml)