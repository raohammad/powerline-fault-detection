## Powerline Fault Detection – YOLOv8 Training & Inference

This folder provides a **minimal but complete setup**  yet complete setup for training a YOLOv8 model to detect powerline assets, including poles, wires, and insulators, and to perform inference on sample images. Currently, for POC purposes, it focuses on detecting poles, but the same workflow can be easily extended to include additional asset classes.

All code for **training and inference** lives under `powerline-fault-detection/` as requested.

---

### What this delivers (summary)

- **Data configuration**
  - YOLOv8 dataset configuration in `dataset.yaml` using:
    - `images/` as the image source (currently 5 drone images).
    - `labels/` containing YOLO‑format annotations for those images.
  - One object classes configured:
    - `1: powerline_pole`

- **Labeling pipeline**
  - Open source `Label Studio` dockerized image is used
  - 5 images from dataset were labelled
  - For demonstration purposes, only pole detection is done
  - Adding new classes and labels for Yolo training purposes can be done

- **Training pipeline**
  - `train.py` script that:
    - Loads a pre‑trained `yolov8n.pt` checkpoint.
    - Fine‑tunes it on your annotated images.
    - Writes training artifacts (metrics and weights) to `runs/detect/powerline_yolov8n/`.

- **Inference pipeline**
  - `infer.py` script that:
    - Loads the trained model from `runs/detect/powerline_yolov8n/weights/best.pt` (if available) or falls back to `yolov8n.pt`.
    - Runs detection on either:
      - All images in `images/`, or
      - A specific image path passed via `--source`.
    - Saves annotated output images under `runs/detect/powerline_inference/`.

- **Environment & dependencies**
  - `requirements.txt` listing the Python packages required (Ultralytics YOLOv8, Torch, etc.).
  - My preferred environment is setup using Conda

This is enough to go from **raw annotated images → trained YOLOv8 model → visual detections** on  powerline imagery.

---

### 1. Directory Structure

Expected structure (you already have the `images/` folder with JPGs):

```text
powerline-fault-detection/
  README.md
  requirements.txt
  dataset.yaml
  train.py
  infer.py
  images/
    Copy of IMG00108.JPG
    Copy of IMG00109.JPG
    ...
  labels/
    Copy of IMG00108.txt
    Copy of IMG00109.txt
    ...
  runs/
    (created automatically by training/inference)
```

- `images/`: input JPG images.
- `labels/`: YOLO‑format label files (one `.txt` per image).
- `dataset.yaml`: dataset configuration for YOLOv8.
- `train.py`: script to fine‑tune YOLOv8 on your labelled images.
- `infer.py`: script to run inference using the trained model.
- `powerline-pole-detection/runs/detect/powerline_inference`: results are produced under this directory

---

### 2. Training the YOLOv8 Model

Once labels are in place:

```bash
cd powerline-fault-detection
python train.py
```

What this does:
- Uses a pre‑trained `yolov8n.pt` as a starting point.
- Trains on your images + labels specified in `dataset.yaml`.
- Writes model checkpoints to `runs/detect/powerline_yolov8n/`.

The main output model is typically:

```text
runs/detect/powerline_yolov8n/weights/best.pt
```

---

### 3. Running Inference

After training, run:

```bash
cd powerline-fault-detection
python infer.py
```

By default this will:
- Load `runs/detect/powerline_yolov8n/weights/best.pt` if it exists, otherwise `yolov8n.pt`.
- Run inference on all images in `images/`.
- Save annotated images under `runs/detect/powerline_inference/`.

You can change the source folder or a single image using CLI args, e.g.:

```bash
python infer.py --source test_images/IMG00108.JPG
```

---

### 7. How to make it Production Grade

The current setup is deliberately minimal. Even then it provides end to end functioning implementation. In order to deploy to production;

1. Annotate more images using LabelStudio (atleast 50) - currently 5 images are used for demo
2. Include additional label classes like `wire`, `insulator`and `vegetation` (and defects)
3. `Yolov8`is a small footprint so it can simply be put inside a docker image
4. This docker image will be run by the ECS (taking the images from S3 instead of local)
