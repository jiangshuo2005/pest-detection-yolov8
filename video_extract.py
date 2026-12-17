import cv2
import os

# 1. 填入存放你所有待处理视频的【文件夹】路径
video_dir = r'E:\deeplearning\ultralytics-8.3.163\datasets\pest.v9i.yolov8\7.17'

# 2. 提取出来的图片统一保存在这里
output_dir = r'E:\deeplearning\ultralytics-8.3.163\datasets\pest.v9i.yolov8\7.17\new'
os.makedirs(output_dir, exist_ok=True)

# 抽帧间隔：30 就是每 30 帧（约1秒）抽1张
frame_interval = 15

print("开始批量抽帧...")

# 自动遍历 video_dir 文件夹下的所有文件
for filename in os.listdir(video_dir):

    # 只挑选以 .mp4 结尾的视频文件（如果是其他格式可以改成 .avi 等）
    if filename.endswith('.mp4'):
        video_path = os.path.join(video_dir, filename)

        # 获取不带后缀的视频名（比如把 "0717-4.mp4" 变成 "0717-4"）
        video_name = os.path.splitext(filename)[0]

        cap = cv2.VideoCapture(video_path)
        count = 0
        saved = 0

        print(f"正在处理视频: {filename} ...")

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # 达到间隔条件，保存图片
            if count % frame_interval == 0:
                # 命名方式变成：视频名_序号.jpg (例如: 0717-4_0001.jpg)
                save_path = os.path.join(output_dir, f"{video_name}_{saved:04d}.jpg")
                cv2.imwrite(save_path, frame)
                saved += 1

            count += 1

        cap.release()
        print(f" -> {filename} 提取完毕，共提取 {saved} 张图片。")

print(f"\n所有视频处理完成！所有图片已保存在: {output_dir}")