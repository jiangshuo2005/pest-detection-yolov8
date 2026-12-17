from ultralytics import YOLO

import cv2
if __name__ == '__main__':
    model=YOLO(r"yolov8n.pt")

    results= model(
        source= 0,
        stream=True
    )

    for result in results:
        plotted=result.plot()
        cv2.imshow("yolo inference",plotted)
        if cv2.waitKey(1)&0xff==ord('q'):
            break