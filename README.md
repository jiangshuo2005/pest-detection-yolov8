# Multi-Stage Agricultural Pest Detection (YOLOv8n)

A 3-class agricultural pest detection and real-time inference project based on **Ultralytics YOLOv8n**, covering three developmental stages: `Adult`, `Larvae`, and `Pupae`.

## Results

Trained on `640×640` images for `50 epochs` (`batch=16`):

| Run | Precision | Recall | mAP50 | mAP50-95 |
| --- | --- | --- | --- | --- |
| `pest_train_v1` (epoch 50) | 91.25% | 91.27% | **94.06%** (best 94.68%) | 81.04% |
| `pest_train_v2` (epoch 50) | 88.58% | **93.30%** | **94.24%** | 79.65% |

![Training Results](results/results.png)

## Project Structure

- `data.yaml`: Dataset configuration (`nc=3`, `['Adult', 'Larvae', 'Pupae']`).
- `pest_train.py`: YOLOv8n training script (`640×640`, 50 epochs).
- `pest_test.py`: Test-split evaluation script.
- `mycam.py` / `mypredict.py`: Real-time camera & image/video inference with OpenCV.
- `video_extract.py`: Video frame extraction utility for dataset preparation.
- `results/`: Training curves, PR curve, and confusion matrix.

## Quick Start

```bash
pip install -r requirements.txt

# Train
python pest_train.py

# Evaluate on test split
python pest_test.py

# Real-time camera inference
python mycam.py
```
