from ultralytics import YOLO
if __name__ == '__main__':
    model=YOLO(r'E:\deeplearning\ultralytics-8.3.163\run\detect\pest_train_v1\weights\best.pt')
    metrics = model.val(
        data=r'E:\deeplearning\ultralytics-8.3.163\datasets\pest.v9i.yolov8\data.yaml',
        split='test',
        batch=16,
        device='0',
        project='runs/detect',
        name='pest_test_metrics'
    )