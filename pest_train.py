
from ultralytics import YOLO

if __name__ == '__main__':
    model = YOLO('yolov8n.pt')
    results = model.train(
        data= r'E:\deeplearning\ultralytics-8.3.163\datasets\pest_segmentation.yolov8\data.yaml',
        epochs=50,
        imgsz=640,
        batch=16,
        workers=4,
        device='0',
        project='run/detect',
        cache=True,
        name='pest_train_v2'
    )
