from ultralytics import YOLO

model = YOLO(r"E:\deeplearning\ultralytics-8.3.163\yolov8n.pt")
model.predict(
    source=0,#r"ultralytics\assets",
    save = False,
    show = True
)
